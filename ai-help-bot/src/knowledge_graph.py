import json, networkx as nx

class KG:
    def __init__(self, path="data/knowledge_graph.json"):
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        self.G = nx.Graph()
        self.G.add_nodes_from([n["id"] for n in data["nodes"]])
        self.G.add_edges_from([(e["source"], e["target"]) for e in data["edges"]])

    def related(self, node):
        return list(self.G.neighbors(node))
