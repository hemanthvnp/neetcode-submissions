class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visited = set()
        count = 0
        for i in range(n):
            if i not in visited:
                q = deque([i])
                visited.add(i)
                count+=1
            while q:
                x = q.popleft()
                for nei in adj[x]:
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
        return count