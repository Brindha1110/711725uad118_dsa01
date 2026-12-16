
from collections import deque

def num_islands(grid):
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    # Visit every cell
    for r in range(rows):
        for c in range(cols):

            # If land is found
            if grid[r][c] == "1":
                count += 1

                # Add starting cell to queue
                queue = deque([(r, c)])
                grid[r][c] = "0"

                # BFS
                while queue:
                    x, y = queue.popleft()

                    # Check four directions
                    for dx, dy in [(-1, 0), (1, 0),
                                   (0, -1), (0, 1)]:

                        nx = x + dx
                        ny = y + dy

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
