
# Multi-Agent RL Sandbox (Synchronous)

This project is a synchronous, step-based micro multi-agent sandbox demonstrating:
- Agents: Scheduler, MailChecker, Notifier
- Router middleware (visible terminal + CSV communication logs)
- Q-learning based Notifier agent (tabular)
- CSV logging for state/action/reward/confidence
- Visualization: reward curve and communication graph (PNG files)

## Run
1. Create & activate a virtual environment (recommended):
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate

2. Install requirements:
   pip install -r requirements.txt

3. Run the demo:
   python main.py

Outputs will be written into `data/`:
- `reward_log.csv` (state/action/reward logs)
- `comm_log.csv` (message exchange logs)
- `reward_curve.png` (average reward per episode)
- `comm_graph.png` (communication graph)
- `q_table.json` (saved Q-table)
