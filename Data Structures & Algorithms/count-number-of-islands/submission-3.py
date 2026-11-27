class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        x = -1
        y = -1
        count = 0
        visited = set()
        def bfs(x,y):
            if (x, y) in visited or grid[x][y] == "0":
                return
            visited.add((x,y))
            if x-1>=0:
                bfs(x-1,y)
            if y-1>=0:
                bfs(x,y-1)
            if x+1<n:
                bfs(x+1,y)
            if y+1<m:
                bfs(x,y+1)
        for i in range(n):
            for j in range(m):
                if (i,j) in visited:
                    continue
                if grid[i][j]=="1":
                    count+=1
                    bfs(i,j)
        return count

                    
        