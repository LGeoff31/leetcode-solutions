class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        distinct_elements = [string for string in arr if freq[string] == 1]
        if len(distinct_elements) >= k:
            return distinct_elements[k-1]
        return ""