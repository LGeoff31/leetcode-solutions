class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        lst = sorted([(key, freq) for key, freq in Counter(s).items()], key=lambda x:x[1])
        return sum(lst[i][1] for i in range(len(lst) - k))