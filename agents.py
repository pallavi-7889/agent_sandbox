
# agents.py
from typing import Dict, Any
from datetime import datetime
import random

class BaseAgent:
    def __init__(self, name: str, router, logger=None):
        self.name = name
        self.router = router
        self.logger = logger

    def receive(self, sender: str, msg_type: str, payload: Dict[str, Any]):
        print(f"[{self.name}] Received from {sender}: {msg_type} | {payload}")

class Scheduler(BaseAgent):
    def __init__(self, name, router, logger=None):
        super().__init__(name, router, logger)

    def tick(self, step: int):
        # Scheduler instructs MailChecker to tick
        self.router.send(self.name, 'MailChecker', 'tick', {'step': step})

class MailChecker(BaseAgent):
    def __init__(self, name, router, logger=None):
        super().__init__(name, router, logger)
        self.unread = 0

    def receive(self, sender: str, msg_type: str, payload):
        if msg_type == 'tick':
            if random.random() < 0.35:
                arrived = random.randint(1,3)
                self.unread += arrived
                print(f"[MailChecker] new mail +{arrived} -> unread={self.unread}")
            # send status to notifier
            self.router.send(self.name, 'Notifier', 'mail_status', {'unread': self.unread})
        elif msg_type == 'mark_read':
            count = min(payload.get('count', 1), self.unread)
            self.unread -= count
            print(f"[MailChecker] marked {count} read -> unread={self.unread}")
        elif msg_type == 'check_request':
            # reply to requester with status
            self.router.send(self.name, sender, 'mail_status', {'unread': self.unread})
        else:
            print(f"[MailChecker] Unknown msg {msg_type} from {sender}")

class Notifier(BaseAgent):
    def __init__(self, name, router, qlearner, logger=None):
        super().__init__(name, router, logger)
        self.q = qlearner

    def state_from_unread(self, unread: int) -> str:
        if unread == 0:
            return 'no_mail'
        if unread <= 2:
            return 'few'
        return 'many'

    def receive(self, sender: str, msg_type: str, payload):
        if msg_type == 'mail_status':
            unread = int(payload.get('unread', 0))
            state = self.state_from_unread(unread)
            action = self.q.choose(state)
            if action == 'notify':
                reward = 1.0 if unread > 0 else -0.2
            elif action == 'check_mail':
                reward = 0.2
            elif action == 'mark_read':
                reward = 0.8 if unread > 0 else -0.1
            else:
                reward = 0.0
            if action == 'notify':
                self.router.send(self.name, 'Scheduler', 'notify', {'unread': unread})
            elif action == 'check_mail':
                self.router.send(self.name, 'MailChecker', 'check_request', {})
            elif action == 'mark_read':
                if unread > 0:
                    self.router.send(self.name, 'MailChecker', 'mark_read', {'count': 1})
            # log reward
            if self.logger:
                self.logger.log(datetime.now().isoformat(), state, action, reward, getattr(self.logger, 'current_episode', 0), getattr(self.logger, 'current_step', 0))
            next_state = 'no_mail' if action in ('check_mail','mark_read') else state
            self.q.update(state, action, reward, next_state)
            print(f"[Notifier] state={state} action={action} reward={reward:.2f}")
        else:
            print(f"[Notifier] Unknown msg {msg_type} from {sender}")
