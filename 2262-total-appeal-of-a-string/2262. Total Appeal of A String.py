class Solution:
    def appealSum(self, s: str) -> int:
        """
        abbca

        O(26n)

        """
        total = 0
        last = {}

        for i in range(len(s)):
            last[s[i]] = i
            for idx in last.values():
                total += idx + 1

        return total