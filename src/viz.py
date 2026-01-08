import matplotlib.pyplot as plt
import networkx as nx


def plot_network(G, node_size=50, with_labels=False):
    """
    Plot a NetworkX graph.
    """
    plt.figure(figsize=(8, 8))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, node_size=node_size, with_labels=with_labels)
    plt.show()
