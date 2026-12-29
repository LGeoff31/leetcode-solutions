class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:  
            return sum(s * i for i, s in enumerate(sorted(score), 1))

        pre = [0] * n  
        for u, v in edges:
            pre[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0
        for mask in range(1 << n):
            if dp[mask] == -1:     
                continue
            pos = mask.bit_count() + 1
            for v in range(n):
                if not mask >> v & 1 and pre[v] & mask == pre[v]:
                    new = mask | 1 << v
                    dp[new] = max(dp[new], dp[mask] + score[v] * pos)
        return dp[-1]