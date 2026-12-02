"""
Вспомогательные функции.
"""
import igraph as ig

# граф и размер графа
def read_graph(fname: str) -> tuple[ig.Graph, int]:
    g = ig.Graph.Read_Adjacency(f=fname, attribute="w", sep=",", mode="undirected")
    return g, g.vcount