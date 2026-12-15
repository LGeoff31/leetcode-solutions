class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        res = []
        seen = set()

        rows, cols = len(land), len(land[0])

        def bfs(r,c):
            queue = deque([(r,c)])
            max_r, max_c = r, c
            seen.add((r,c))

            while queue:
                r, c = queue.popleft()
                max_r, max_c = max(max_r, r), max(max_c, c)

                if r+1 < rows and land[r+1][c] == 1 and (r+1,c) not in seen:
                    queue.append((r+1, c))
                    seen.add((r+1, c))
                if c+1 < cols and land[r][c+1] == 1 and (r, c+1) not in seen:
                    queue.append((r, c+1))
                    seen.add((r, c+1))

                if r+1 < rows and c+1 < cols and land[r+1][c+1] == 1 and land[r][c+1] == 1 and (r+1, c+1) not in seen:
                    queue.append((r+1, c+1))
                    seen.add((r+1, c+1))
            return max_r, max_c
            
        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1 and (r,c) not in seen:
                    max_r, max_c = bfs(r,c)
                    res.append([r, c, max_r, max_c])
        return res