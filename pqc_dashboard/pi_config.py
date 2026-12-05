"""Deployment settings shared by live inference and recorded replay."""
import os
import re
TARGET = os.environ.get('PQC_PI_TARGET', 'chinmay@10.54.124.253')
REMOTE = os.environ.get('PQC_PI_REMOTE', '/home/chinmay/ids/lstm_pilot')
CONTROL = os.environ.get('PQC_PI_CONTROL', '/tmp/lstm-pi-resume')
VM_USER = os.environ.get('PQC_VM_USER', 'vboxuser')
if not re.fullmatch(r'[a-z_][a-z0-9_-]*@[a-zA-Z0-9.-]+', TARGET):
    raise ValueError('Invalid PQC_PI_TARGET; expected user@hostname or user@IPv4')
if not re.fullmatch(r'/[a-zA-Z0-9_./-]+', REMOTE):
    raise ValueError('PQC_PI_REMOTE must be an absolute path without shell metacharacters')
