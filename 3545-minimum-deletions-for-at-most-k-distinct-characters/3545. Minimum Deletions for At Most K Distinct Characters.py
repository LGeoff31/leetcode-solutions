class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        return sum(sorted([count for _, count in Counter(s).items()])[:-k])         
