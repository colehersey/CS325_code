from typing import List, Tuple

def connect_bridges(G: List[List[int]]) -> List[Tuple[int, int, int]]:
    n = len(G)  # number of vertices (islands)

    in_mst = [False] * n      # tracks which vertices are already in the MST
    key = [float("inf")] * n  # key[v] = minimum edge weight to connect v to MST
    parent = [-1] * n         # parent[v] = vertex that connects v into MST

    key[0] = 0 

    for _ in range(n):  # at most n vertices will be added to MST
        # choose vertex u not yet in MST with smallest connection cost
        u = min((v for v in range(n) if not in_mst[v]), key=lambda v: key[v])

        in_mst[u] = True  # add u to MST

        # update ("relax") all neighbors of u
        for v in range(n):
            # G[u][v] > 0 ensures edge exists (0 = no edge)
            # update if v not yet in MST and we found cheaper connection
            if G[u][v] > 0 and not in_mst[v] and G[u][v] < key[v]:
                key[v] = G[u][v]     # update best known cost
                parent[v] = u       # record where that edge came from

    # build final edge list from parent array (skip root 0)
    return [(parent[v], v, key[v]) for v in range(1, n)]