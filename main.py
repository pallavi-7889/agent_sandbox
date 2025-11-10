# main.py
"""
Simplified version for 10 simulated tasks demonstration.
This script:
- Runs 10 tasks (episodes)
- Shows clear agent communication in terminal
- Logs communication & rewards
- Generates reward curve & communication graph
"""

from router import Router
from agents import Scheduler, MailChecker, Notifier
from rl_core import QLearner
from logger import CSVLogger, CommLogger
from visualizer import plot_reward_curve, plot_comm_graph
from pathlib import Path
import time

# Output folder and file paths
OUT = Path("data")
OUT.mkdir(parents=True, exist_ok=True)
REWARD_CSV = OUT / "reward_log.csv"
COMM_CSV = OUT / "comm_log.csv"
REWARD_PNG = OUT / "reward_curve.png"
COMM_PNG = OUT / "comm_graph.png"
QTABLE_PATH = OUT / "q_table.json"

def run_simulation(tasks=10):
    """
    Run exactly 10 simulated tasks (episodes).
    Each episode runs 10 steps (can adjust if needed).
    """
    comm_logger = CommLogger(str(COMM_CSV))
    reward_logger = CSVLogger(str(REWARD_CSV))
    actions = ['notify', 'check_mail', 'mark_read', 'delay']
    q = QLearner(actions=actions, alpha=0.6, gamma=0.8, epsilon=0.3)

    router = Router(comm_logger=comm_logger)
    scheduler = Scheduler('Scheduler', router, logger=reward_logger)
    mail_checker = MailChecker('MailChecker', router, logger=reward_logger)
    notifier = Notifier('Notifier', router, q, logger=reward_logger)

    # Register agents
    router.register('Scheduler', scheduler)
    router.register('MailChecker', mail_checker)
    router.register('Notifier', notifier)

    print("\n🔄 Running 10 simulated tasks...\n")
    for episode in range(1, tasks + 1):
        print(f"\n=== Simulated Task {episode} ===")
        reward_logger.current_episode = episode

        # Each task runs 10 communication cycles
        for step in range(1, 11):
            reward_logger.current_step = step
            scheduler.tick(step)
            time.sleep(0.05)  # Short pause for readability

        # Decrease exploration (epsilon)
        q.epsilon = max(0.05, q.epsilon * 0.95)

    # Save learned Q-table
    q.save(str(QTABLE_PATH))

    # Generate visualizations
    comparison_png = OUT / "reward_comparison.png"
    plot_reward_curve(REWARD_CSV, REWARD_PNG, comparison_png)
    plot_comm_graph(COMM_CSV, COMM_PNG)
    print("\n✅ Done. Outputs saved to ./data/")
    print("- reward_curve.png (trend)")
    print("- reward_comparison.png (before vs after)")
    print("- comm_graph.png")

if __name__ == "__main__":
    run_simulation(tasks=10)
