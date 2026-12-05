from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import CONFIG_DISPATCHER, MAIN_DISPATCHER
from ryu.controller.handler import set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import packet, ethernet, ipv4, tcp, ether_types


class PQSNController(app_manager.RyuApp):
    # Tell Ryu we want to use OpenFlow version 1.3
    OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

    def __init__(self, *args, **kwargs):
        super(PQSNController, self).__init__(*args, **kwargs)
        # MAC address table: stores which port each host is on
        # Format: { datapath_id: { mac_address: port_number } }
        self.mac_to_port = {}

        # Track which host pairs have already triggered a handshake
        # So we don't trigger it on every single packet
        # Format: { (src_ip, dst_ip) }
        self.secured_pairs = set()

    @set_ev_cls(ofp_event.EventOFPSwitchFeatures, CONFIG_DISPATCHER)
    def switch_features_handler(self, ev):
        """
        Called once when a switch connects to Ryu.
        We install a default 'table-miss' rule that says:
        'If no other rule matches, send the packet to the controller (Ryu)'
        Without this rule, unknown packets would just get dropped.
        """
        datapath = ev.msg.datapath        # the switch that just connected
        ofproto = datapath.ofproto        # OpenFlow constants for this switch
        parser = datapath.ofproto_parser  # used to build OpenFlow messages

        # Match ALL packets (empty match = wildcard)
        match = parser.OFPMatch()

        # Action: send packet to controller
        actions = [parser.OFPActionOutput(ofproto.OFPP_CONTROLLER,
                                          ofproto.OFPCML_NO_BUFFER)]

        # Install this as a low priority rule (priority=0)
        # Any specific rule we add later will have higher priority and win
        self.add_flow(datapath, priority=0, match=match, actions=actions)
        self.logger.info("Switch connected. Table-miss rule installed.")

    def add_flow(self, datapath, priority, match, actions):
        """
        Helper function to install a flow rule on the switch.
        A flow rule tells the switch: 'when you see THIS, do THAT'
        """
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser

        # Wrap actions in an ApplyActions instruction
        inst = [parser.OFPInstructionActions(ofproto.OFPIT_APPLY_ACTIONS, actions)]

        # Build the flow mod message
        mod = parser.OFPFlowMod(
            datapath=datapath,
            priority=priority,
            match=match,
            instructions=inst
        )

        # Send the rule to the switch
        datapath.send_msg(mod)

    @set_ev_cls(ofp_event.EventOFPPacketIn, MAIN_DISPATCHER)
    def packet_in_handler(self, ev):
        """
        Called every time the switch receives a packet it doesn't have a rule for.
        This is where all our logic lives.
        """
        msg = ev.msg                      # the full OpenFlow message
        datapath = msg.datapath           # which switch sent this
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser
        in_port = msg.match['in_port']    # which port the packet came in on

        # Parse the raw packet data into layers we can inspect
        pkt = packet.Packet(msg.data)

        # Extract the Ethernet layer (always present)
        eth = pkt.get_protocol(ethernet.ethernet)
        if eth is None:
            return  # not a valid ethernet frame, ignore

        dst_mac = eth.dst  # destination MAC address
        src_mac = eth.src  # source MAC address
        dpid = datapath.id # switch ID

        # --- MAC Learning ---
        # Remember which port this source MAC came from
        self.mac_to_port.setdefault(dpid, {})
        self.mac_to_port[dpid][src_mac] = in_port

        # Decide which port to send the packet out on
        if dst_mac in self.mac_to_port[dpid]:
            out_port = self.mac_to_port[dpid][dst_mac]  # we know where to send it
        else:
            out_port = ofproto.OFPP_FLOOD  # we don't know, flood to all ports

        actions = [parser.OFPActionOutput(out_port)]

        # If we know the destination port, install a flow rule so future
        # packets go directly through the switch without coming to Ryu
        if out_port != ofproto.OFPP_FLOOD:
            match = parser.OFPMatch(in_port=in_port, eth_dst=dst_mac)
            self.add_flow(datapath, priority=1, match=match, actions=actions)

        # --- IPv6 Filter ---
        # Ignore all IPv6 traffic (background noise)
        if eth.ethertype == ether_types.ETH_TYPE_IPV6:
            self._send_packet(datapath, msg, actions)
            return

        # --- IPv4 Traffic Detection ---
        ip_pkt = pkt.get_protocol(ipv4.ipv4)
        if ip_pkt is None:
            # Not an IPv4 packet, just forward it normally
            self._send_packet(datapath, msg, actions)
            return

        src_ip = ip_pkt.src  # source IP e.g. 10.0.0.1
        dst_ip = ip_pkt.dst  # destination IP e.g. 10.0.0.2

        # --- TCP Detection ---
        tcp_pkt = pkt.get_protocol(tcp.tcp)
        if tcp_pkt is None:
            # IPv4 but not TCP (could be ICMP ping etc), just forward
            self._send_packet(datapath, msg, actions)
            return

        # We have a real IPv4 TCP packet!
        pair = (src_ip, dst_ip)

        if pair not in self.secured_pairs:
            # First time we see TCP traffic between this pair of hosts
            self.logger.info("=" * 55)
            self.logger.info("[ALERT] Meaningful TCP traffic detected!")
            self.logger.info("        Source IP:      %s", src_ip)
            self.logger.info("        Destination IP: %s", dst_ip)
            self.logger.info("        Source port:    %s", tcp_pkt.src_port)
            self.logger.info("        Dest port:      %s", tcp_pkt.dst_port)
            self.logger.info(">> Kyber handshake would trigger here!")
            self.logger.info("=" * 55)

            # Mark this pair as secured so we don't trigger again
            self.secured_pairs.add(pair)
        else:
            # We've already secured this pair, just log quietly
            self.logger.info("[SECURED] Traffic from %s to %s is secured.", src_ip, dst_ip)

        # Forward the packet normally
        self._send_packet(datapath, msg, actions)

    def _send_packet(self, datapath, msg, actions):
        """
        Helper to actually forward the packet out of the switch.
        """
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser

        data = None
        if msg.buffer_id == ofproto.OFP_NO_BUFFER:
            data = msg.data  # packet not buffered, include full data

        out = parser.OFPPacketOut(
            datapath=datapath,
            buffer_id=msg.buffer_id,
            in_port=msg.match['in_port'],
            actions=actions,
            data=data
        )
        datapath.send_msg(out)
