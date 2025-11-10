
# rl_core.py
import random
from typing import Dict, Tuple, List

class QLearner:
    def __init__(self, actions: List[str], alpha: float = 0.6, gamma: float = 0.8, epsilon: float = 0.3):
        self.actions = actions[:]
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.Q: Dict[Tuple[str, str], float] = {}

    def get_q(self, state: str, action: str) -> float:
        return self.Q.get((state, action), 0.0)

    def choose(self, state: str, explore: bool = True) -> str:
        import random as _r
        if explore and _r.random() < self.epsilon:
            return _r.choice(self.actions)
        vals = {a: self.get_q(state, a) for a in self.actions}
        maxv = max(vals.values()) if vals else 0.0
        best = [a for a, v in vals.items() if v == maxv]
        return _r.choice(best)

    def update(self, state: str, action: str, reward: float, next_state: str):
        old = self.get_q(state, action)
        future_vals = [self.get_q(next_state, a) for a in self.actions]
        target = reward + self.gamma * (max(future_vals) if future_vals else 0.0)
        new = old + self.alpha * (target - old)
        self.Q[(state, action)] = new

    def save(self, path: str):
        import json
        out = {f"{s}||{a}": v for (s,a), v in self.Q.items()}
        with open(path, 'w') as f:
            json.dump(out, f, indent=2)

    def load(self, path: str):
        import json
        with open(path) as f:
            raw = json.load(f)
        self.Q = {}
        for k, v in raw.items():
            s, a = k.split('||')
            self.Q[(s,a)] = v
