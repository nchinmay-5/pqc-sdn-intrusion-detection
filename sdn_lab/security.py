"""Authenticated, run-specific requests restricted to the isolated lab inventory."""

import hashlib
import hmac
import json
import re


def canonical(payload):
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def signed(payload, secret):
    return {"request": payload, "signature": hmac.new(secret, canonical(payload), hashlib.sha256).hexdigest()}


def authenticate(envelope, secret, run_id):
    if not isinstance(envelope, dict) or not isinstance(envelope.get("request"), dict):
        raise ValueError("Expected a signed request object")
    payload = envelope["request"]
    signature = envelope["signature"]
    expected = hmac.new(secret, canonical(payload), hashlib.sha256).hexdigest()
    if not isinstance(signature, str) or not hmac.compare_digest(signature, expected):
        raise PermissionError("Invalid request signature")
    if payload.get("run_id") != run_id:
        raise PermissionError("Request belongs to another run")
    if not isinstance(payload.get("request_id"), str) or not re.fullmatch(r"[a-f0-9]{32}", payload["request_id"]):
        raise ValueError("Expected a unique hexadecimal request ID")
    return payload


def validate_flow(payload, config):
    if payload.get("src_ip") not in config["clients"] or payload.get("dst_ip") != config["victim"]:
        raise ValueError("Flow is outside the configured lab endpoints")
    if payload.get("ip_proto") not in [6, 17]:
        raise ValueError("Only lab TCP and UDP flows can be mitigated")
    for name in ["src_port", "dst_port"]:
        if type(payload.get(name)) is not int or not 1 <= payload[name] <= 65535:
            raise ValueError("Invalid transport port")
    if payload["dst_port"] == 22:
        raise ValueError("SSH is excluded from mitigation")
    if type(payload.get("ttl")) is not int or not 1 <= payload["ttl"] <= 30:
        raise ValueError("Rule lifetime must be between 1 and 30 seconds")
    return int(config["clients"][payload["src_ip"]])
