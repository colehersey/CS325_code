from typing import List
def solve_tsp(G: List[List[int]]) -> List[int]:
    """
    - Nearest neighbor heuristic for TSP on an adjacency matrix G.
        - start at node 0
        - each step: go to the nearest unvisited neighbor with a non-zero edge weight
                     visit each node exactly once
                     return to node 0 at the end
    - If there is no valid path for the salesman (no valid next edge), returns the best possible tour that it could build
    """
    n = len(G)
    if n == 0:
        return [] 
    
    visited = [False] * n #track the number of nodes visited
    path = [0] #start at node 0
    visited[0] = True
    curr = 0

    for _ in range(1, n):
        next_node = -1 
        best_w = float("inf") #keep track of the best edge weight seen so far

        #choose the nearest unvisited reachable node that has a non-zero edge weight
        for j in range(n):
            w = G[curr][j]
            if not visited[j] and w > 0 and w < best_w:
                best_w = w
                next_node = j
        
        #get unstuck (pause)
        if next_node == -1:
            break #no valid next node, end the tour early
        
        visited[next_node] = True 
        path.append(next_node)
        curr = next_node

    #return 0 if we can complete the tour by returning to the start node, otherwise return the best tour we could build
    path.append(0)
    return path