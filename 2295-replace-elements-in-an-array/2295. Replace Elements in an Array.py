class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index_map = {}

        for i, n in enumerate(nums):
            index_map[n] = i
        
        for old_val, new_val in operations:
            old_val_idx = index_map[old_val]
            nums[old_val_idx] = new_val
            index_map[new_val] = old_val_idx
            del index_map[old_val]
        
        return nums