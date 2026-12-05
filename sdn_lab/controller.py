"""Learning switch plus authenticated, scoped OpenFlow 1.3 mitigation."""

import hashlib
import json
import os
from pathlib import Path
import time

from ryu.app.wsgi import ControllerBase, WSGIApplication, route
from ryu.controller import ofp_event
from ryu.controller.handler import MAIN_DISPATCHER, DEAD_DISPATCHER, set_ev_cls
from ryu.lib.packet import packet, ethernet, ether_types
from webob import Response

from pqsn_controller import PQSNController
from sdn_lab.security import authenticate, canonical, validate_flow


class IDSController(PQSNController):
    _CONTEXTS = {"wsgi": WSGIApplication}

    def __init__(self, *args, **kwargs):
        super(IDSController, self).__init__(*args, **kwargs)
        self.config = json.loads(Path(os.environ["IDS_LAB_CONFIG"]).read_text())
        self.secret = bytes.fromhex(Path(self.config["secret_file"]).read_text().strip())
        self.datapaths = {}
        self.rules = {}
        self.barriers = {}
        self.flow_xids = {}
        self.cookie_prefix = int(self.config["run_id"][:8], 16) << 32
        self.log_path = Path(self.config["controller_events"])
        kwargs["wsgi"].register(ControlAPI, {"controller": self})

    def record(self, event, **fields):
        with self.log_path.open("a") as target:
            target.write(json.dumps({"event": event, "vm_monotonic_ns": time.monotonic_ns(), **fields}) + "\n")

    @set_ev_cls(ofp_event.EventOFPStateChange, [MAIN_DISPATCHER, DEAD_DISPATCHER])
    def state_change(self, ev):
        if ev.state == MAIN_DISPATCHER:
            self.datapaths[ev.datapath.id] = ev.datapath
        else:
            self.datapaths.pop(ev.datapath.id, None)
        self.record("switch_state", dpid=ev.datapath.id, state=ev.state)

    @set_ev_cls(ofp_event.EventOFPPacketIn, MAIN_DISPATCHER)
    def packet_in_handler(self, ev):
        msg = ev.msg
        datapath = msg.datapath
        eth = packet.Packet(msg.data).get_protocol(ethernet.ethernet)
        if eth is None or eth.ethertype == ether_types.ETH_TYPE_LLDP:
            return
        in_port = msg.match["in_port"]
        table = self.mac_to_port.setdefault(datapath.id, {})
        table[eth.src] = in_port
        out_port = table.get(eth.dst, datapath.ofproto.OFPP_FLOOD)
        actions = [datapath.ofproto_parser.OFPActionOutput(out_port)]
        if out_port != datapath.ofproto.OFPP_FLOOD:
            match = datapath.ofproto_parser.OFPMatch(in_port=in_port, eth_dst=eth.dst)
            self.add_flow(datapath, 1, match, actions)
        self._send_packet(datapath, msg, actions)

    def mitigate(self, payload):
        in_port = validate_flow(payload, self.config)
        request_id = payload["request_id"]
        digest = hashlib.sha256(canonical(payload)).hexdigest()
        if request_id in self.rules:
            old = self.rules[request_id]
            if old["request_sha256"] != digest:
                raise ValueError("Request ID was reused with different content")
            return old
        if len(self.rules) >= 10000:
            raise ValueError("Run request limit reached")
        datapath = self.datapaths.get(int(self.config["dpid"]))
        if datapath is None:
            raise ValueError("Lab switch is disconnected")
        parser = datapath.ofproto_parser
        ofproto = datapath.ofproto
        fields = {"in_port": in_port, "eth_type": 0x0800,
                  "ipv4_src": payload["src_ip"], "ipv4_dst": payload["dst_ip"],
                  "ip_proto": payload["ip_proto"]}
        transport = "tcp" if payload["ip_proto"] == 6 else "udp"
        fields[transport + "_src"] = payload["src_port"]
        fields[transport + "_dst"] = payload["dst_port"]
        cookie = self.cookie_prefix | (len(self.rules) + 1)
        mod = parser.OFPFlowMod(datapath=datapath, cookie=cookie, table_id=0,
                                priority=200, hard_timeout=payload["ttl"], idle_timeout=0,
                                flags=ofproto.OFPFF_SEND_FLOW_REM,
                                match=parser.OFPMatch(**fields), instructions=[])
        datapath.set_xid(mod)
        barrier = parser.OFPBarrierRequest(datapath)
        datapath.set_xid(barrier)
        state = {"request_id": request_id, "request_sha256": digest,
                 "cookie": cookie, "match": fields, "ttl": payload["ttl"],
                 "state": "submitted", "submitted_vm_ns": time.monotonic_ns()}
        self.rules[request_id] = state
        self.flow_xids[(datapath.id, mod.xid)] = request_id
        self.barriers[(datapath.id, barrier.xid)] = request_id
        datapath.send_msg(mod)
        datapath.send_msg(barrier)
        self.record("mitigation_submitted", **state)
        return state

    @set_ev_cls(ofp_event.EventOFPBarrierReply, MAIN_DISPATCHER)
    def barrier_reply(self, ev):
        request_id = self.barriers.pop((ev.msg.datapath.id, ev.msg.xid), None)
        if request_id and self.rules[request_id]["state"] != "failed":
            self.rules[request_id].update(state="barrier_confirmed", confirmed_vm_ns=time.monotonic_ns())
            self.record("barrier_confirmed", request_id=request_id)

    @set_ev_cls(ofp_event.EventOFPErrorMsg, MAIN_DISPATCHER)
    def openflow_error(self, ev):
        request_id = self.flow_xids.get((ev.msg.datapath.id, ev.msg.xid))
        if request_id:
            self.rules[request_id].update(state="failed", error_type=ev.msg.type, error_code=ev.msg.code)
        self.record("openflow_error", request_id=request_id, error_type=ev.msg.type, error_code=ev.msg.code)

    @set_ev_cls(ofp_event.EventOFPFlowRemoved, MAIN_DISPATCHER)
    def flow_removed(self, ev):
        if ev.msg.cookie >> 32 == self.cookie_prefix >> 32:
            self.record("flow_removed", cookie=ev.msg.cookie, packets=ev.msg.packet_count,
                        bytes=ev.msg.byte_count, reason=ev.msg.reason)

    def cleanup(self):
        for datapath in self.datapaths.values():
            parser = datapath.ofproto_parser
            ofproto = datapath.ofproto
            datapath.send_msg(parser.OFPFlowMod(
                datapath=datapath, command=ofproto.OFPFC_DELETE,
                cookie=self.cookie_prefix, cookie_mask=0xffffffff00000000,
                out_port=ofproto.OFPP_ANY, out_group=ofproto.OFPG_ANY,
                match=parser.OFPMatch()))
        self.record("cleanup_submitted")
        return {"state": "cleanup_submitted"}


class ControlAPI(ControllerBase):
    def __init__(self, req, link, data, **config):
        super(ControlAPI, self).__init__(req, link, data, **config)
        self.controller = data["controller"]

    @route("ids", "/v1/{operation}", methods=["POST"], requirements={"operation": "mitigate|status|cleanup"})
    def dispatch(self, req, operation, **kwargs):
        try:
            if len(req.body) > 8192:
                raise ValueError("Request too large")
            envelope = json.loads(req.body)
            app = self.controller
            payload = authenticate(envelope, app.secret, app.config["run_id"])
            if payload.get("operation") != operation:
                raise ValueError("Request operation differs from endpoint")
            if operation == "mitigate":
                result = app.mitigate(payload)
            elif operation == "cleanup":
                result = app.cleanup()
            else:
                result = {"connected_dpids": list(app.datapaths), "rules": app.rules}
            return Response(body=json.dumps(result).encode(), content_type="application/json")
        except PermissionError as error:
            return Response(body=json.dumps({"error": str(error)}).encode(), status=401, content_type="application/json")
        except (ValueError, KeyError, TypeError) as error:
            return Response(body=json.dumps({"error": str(error)}).encode(), status=400, content_type="application/json")
