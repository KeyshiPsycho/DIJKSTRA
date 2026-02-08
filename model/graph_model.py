import networkx as nx


class GraphModel:
    def __init__(self):
        self.graph = nx.DiGraph()

    def clear(self):
        self.graph.clear()

    def load_from_edges(self, edges):
        """
        edges = [(u, v, w), ...]
        """
        self.graph.clear()
        for u, v, w in edges:
            self.graph.add_edge(u, v, weight=w)

    def get_nodes(self):
        return list(self.graph.nodes())

    def is_empty(self):
        return self.graph.number_of_nodes() == 0
