class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if len(nums) - nums.count(0) < 2:
            return 0
        print('reached')
        nums.sort()
        return max(abs(10**5 * nums[0] * nums[1]), abs(10**5 * nums[-1] * nums[-2]), abs(10**5*nums[0]*nums[-1]))
