
# router.py
from typing import Dict, Any
from datetime import datetime
import json

class Router:
    def __init__(self, comm_logger=None):
        self.agents: Dict[str, object] = {}
        self.comm_logger = comm_logger

    def register(self, name: str, agent: object):
        self.agents[name] = agent

    def send(self, sender: str, dest: str, msg_type: str, payload: Dict[str, Any] | None = None):
        payload = payload or {}
        log_line = f"[{datetime.now().strftime('%H:%M:%S')}] {sender} -> {dest} | {msg_type} | {payload}"
        print(log_line)
        if self.comm_logger:
            try:
                self.comm_logger.log_comm(datetime.now().isoformat(), sender, dest, msg_type, json.dumps(payload))
            except Exception:
                self.comm_logger.log_comm(datetime.now().isoformat(), sender, dest, msg_type, str(payload))
        if dest in self.agents:
            self.agents[dest].receive(sender, msg_type, payload)
        else:
            print(f"[Router] WARNING: destination '{dest}' not registered")
