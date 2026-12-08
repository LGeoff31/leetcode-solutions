class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0

        prefix = list(accumulate(nums))

        min_idx = -1
        min_avg = float('inf')

        for i in range(len(nums)):
            first_avg = prefix[i] // (i+1)
            last_avg = (prefix[-1] - prefix[i]) // (len(nums) - i - 1) if i != len(nums) - 1 else 0

            if abs(last_avg - first_avg) < min_avg:
                min_avg = abs(last_avg - first_avg)
                min_idx = i

        return min_idx