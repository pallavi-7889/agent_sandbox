# visualizer.py
import matplotlib.pyplot as plt
import csv
import networkx as nx

def plot_reward_curve(reward_csv, out_png, comparison_png=None):
    episodes = {}
    with open(reward_csv) as f:
        r = csv.reader(f)
        next(r)  # skip header
        for row in r:
            try:
                ep = int(row[5])
                reward = float(row[3])
            except Exception:
                continue
            episodes.setdefault(ep, []).append(reward)

    xs = sorted(episodes.keys())
    ys = [sum(episodes[e])/len(episodes[e]) for e in xs]

    plt.figure(figsize=(7, 4))
    plt.plot(xs, ys, marker="o", color="blue", label="Average Reward")
    plt.title("Average Reward per Episode (Learning Trend)")
    plt.xlabel("Episode")
    plt.ylabel("Average Reward")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_png)
    plt.close()

    # --- Comparison Plot (Before vs After) ---
    if comparison_png:
        plt.figure(figsize=(8, 4))
        # Before = first episode’s average reward baseline
        before = ys[0] if len(ys) > 0 else 0
        after = ys[-1] if len(ys) > 0 else 0
        plt.bar(["Before Learning", "After Learning"], [before, after], color=["gray", "green"])
        plt.title("Before vs After Learning (Reward Comparison)")
        plt.ylabel("Average Reward")
        plt.tight_layout()
        plt.savefig(comparison_png)
        plt.close()

def plot_comm_graph(comm_csv, out_png):
    G = nx.DiGraph()
    with open(comm_csv) as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            sender, receiver = row[1], row[2]
            G.add_edge(sender, receiver)
    plt.figure(figsize=(6, 4))
    nx.draw(G, with_labels=True, node_color="lightblue", node_size=1800, arrows=True)
    plt.title("Agent Communication Graph")
    plt.tight_layout()
    plt.savefig(out_png)
    plt.close()
