class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)

        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        x_parent, y_parent = self.find(x), self.find(y)

        if x_parent != y_parent:
            self.parent[x_parent] = y_parent

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        res = [True] * len(requests)
        union_find = UnionFind()
        graph = defaultdict(list)

        for i, (u, v) in enumerate(requests):
            if union_find.find(u) == union_find.find(v):
                union_find.union(u, v)
                continue
            
            # otherwise, check all restrictions
            for a,b in restrictions:
                if tuple(sorted((union_find.find(a), union_find.find(b)))) == tuple(sorted((union_find.find(u), union_find.find(v)))):
                    res[i] = False
                    break
            else:
                union_find.union(u, v)
            
        return res
