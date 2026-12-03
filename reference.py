"""
Эталонные реализации алгоритмов Дейкстры и Беллмана-Форда. 
Они используются для сравнения реализаций на FPTL и OpenMP. 
"""

import igraph as ig

def dijkstra(fname: str, s: int, t: int):
    g = ig.Graph.Read_Adjacency(f=fname, attribute="w", sep=None, mode="undirected")
    return g.distances(s, t, weights="w", algorithm="dijkstra")[0][0]

def bellman_ford(fname: str, s: int, t: int):
    g = ig.Graph.Read_Adjacency(f=fname, attribute="w", sep=None, mode="undirected")
    return g.distances(s, t, weights="w", algorithm="bellman_ford")[0][0]