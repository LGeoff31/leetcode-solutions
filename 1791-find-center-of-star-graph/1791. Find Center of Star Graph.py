class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

            if len(adj[u]) > 1:
                return u
            if len(adj[v]) > 1:
                return v