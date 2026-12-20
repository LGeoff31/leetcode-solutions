class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0

        for l in range(len(nums)):
            min_elem = nums[l]
            max_elem = nums[l]
            for r in range(l+1, len(nums)):
                min_elem = min(min_elem, nums[r])
                max_elem = max(max_elem, nums[r])
                total += max_elem - min_elem
        return total