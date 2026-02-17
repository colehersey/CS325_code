from collections import deque
from typing import List

def minEffort(puzzle: List[List[int]]) -> int:
    """
    Binary Search + BFS solution.

    binary search the answer (effort threshold E).

    for each E, we run a BFS that only allows moves where:
        abs(height(curr) - height(next)) <= E.

    if BFS can reach the target under E, then E is feasible.
    """
    #defense check
    if not puzzle or not puzzle[0]:
        return 0

    m, n = len(puzzle), len(puzzle[0])

    # compute a safe upper bound for effort E, which is the maximum possible height difference in the grid.
    # cannot exceed (maxHeight - minHeight).
    min_h = min(min(row) for row in puzzle)
    max_h = max(max(row) for row in puzzle)  
    lo, hi = 0, max_h - min_h

    def can_reach(E: int) -> bool:
        """
        returns True if we can reach (m-1,n-1) from (0,0)
        using ONLY moves whose step difference <= E.
        """
        q = deque()
        q.append((0, 0))  # enqueue start cell (row, col)

        # visited[r][c] prevents revisiting the same cell and looping
        visited = [[False] * n for _ in range(m)]
        visited[0][0] = True

        while q:
            r, c = q.popleft()  # dequeue in FIFO order (BFS)

            # if we reached the goal, E is feasible
            if r == m - 1 and c == n - 1:
                return True

            curr_height = puzzle[r][c]

            #xplore all directions (down, up, right, left)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc

                # bounds check + not visited yet
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    #block steps that are too steep (violate E threshold)
                    if abs(curr_height - puzzle[nr][nc]) <= E:
                        visited[nr][nc] = True  # mark before enqueue to avoid duplicates
                        q.append((nr, nc))
        # tried all reachable cells under E, but never reached the goal.
        return False

    # Binary search for smallest feasible effort
    # Invariant: answer is in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2  # candidate effort threshold

        if can_reach(mid):
            # mid works, so try smaller effort
            hi = mid
        else:
            # mid too small, must increase effort threshold
            lo = mid + 1

    # lo == hi is the minimum feasible effort
    return lo