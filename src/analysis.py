import networkx as nx


def compute_pagerank(G, alpha=0.85):
    """
    Compute PageRank scores for a given NetworkX graph.
    """
    return nx.pagerank(G, alpha=alpha)
