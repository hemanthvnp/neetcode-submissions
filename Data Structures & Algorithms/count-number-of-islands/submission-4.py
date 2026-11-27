from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        n, m = len(grid), len(grid[0])
        count = 0

        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    count += 1
                    queue = deque([(i, j)])
                    grid[i][j] = "0"

                    while queue:
                        x, y = queue.popleft()

                        for dx, dy in [(1, 0), (-1, 0),
                                       (0, 1), (0, -1)]:
                            nx, ny = x + dx, y + dy

                            if (0 <= nx < n and
                                0 <= ny < m and
                                grid[nx][ny] == "1"):

                                grid[nx][ny] = "0"
                                queue.append((nx, ny))

        return count