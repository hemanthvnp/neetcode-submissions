from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxcount = 0
        if not grid or not grid[0]:
            return 0
        n,m = len(grid),len(grid[0])
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    count=1
                    queue = deque([(i,j)])
                    grid[i][j]=0
                    while queue:
                        x,y = queue.popleft()
                        for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
                            sx = x+dx
                            sy = y+dy
                            if 0<=sx<n and 0<=sy<m and grid[sx][sy]==1:
                                count+=1
                                grid[sx][sy]=0
                                queue.append((sx,sy))
                    maxcount = max(count,maxcount)
        return maxcount