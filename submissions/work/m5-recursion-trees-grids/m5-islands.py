
from collections import deque

def num_islands(grid):
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    # Check every cell
    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == "1":
                count += 1

                # Start BFS
                queue = deque([(r, c)])
                grid[r][c] = "0"

                while queue:
                    x, y = queue.popleft()

                    # Check four directions
                    for dx, dy in [(-1, 0), (1, 0),
                                   (0, -1), (0, 1)]:
                        nx, ny = x + dx, y + dy

                        if (0 <= nx < rows and
                            0 <= ny < cols and
                            grid[nx][ny] == "1"):

                            grid[nx][ny] = "0"
                            queue.append((nx, ny))

    return count


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]

print(num_islands(grid))
