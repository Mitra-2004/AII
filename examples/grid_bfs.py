"""Breadth-first search alternative to the greedy grid walkthrough in p2.py.

Run python examples/grid_bfs.py to validate success, failure and start=goal.
0 means open and 1 means blocked. Paths include both endpoints.
"""
from collections import deque


def shortest_path(grid, start, goal):
    if not grid or not grid[0] or any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("Expected a nonempty rectangular grid.")
    rows, cols = len(grid), len(grid[0])

    def open_cell(cell):
        r, c = cell
        return 0 <= r < rows and 0 <= c < cols and grid[r][c] == 0

    if not open_cell(start) or not open_cell(goal):
        return None
    queue = deque([start])
    parents = {start: None}
    while queue:
        cell = queue.popleft()
        if cell == goal:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parents[cell]
            return path[::-1]
        r, c = cell
        for nxt in ((r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c)):
            if nxt not in parents and open_cell(nxt):
                parents[nxt] = cell
                queue.append(nxt)
    return None


if __name__ == "__main__":
    grid = [[0, 0, 0], [1, 1, 0], [0, 0, 0]]
    assert shortest_path(grid, (0, 0), (2, 2)) == [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
    assert shortest_path([[0, 1, 0]], (0, 0), (0, 2)) is None
    assert shortest_path([[0]], (0, 0), (0, 0)) == [(0, 0)]
    assert shortest_path([[1]], (0, 0), (0, 0)) is None
    print("Grid BFS examples passed.")
