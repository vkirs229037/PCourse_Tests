"""
Вспомогательные функции.
"""
import igraph as ig

def read_graph(fname: str) -> ig.Graph:
    return ig.Graph.Read_Adjacency(f=fname, attribute="w", sep=",", mode="undirected")