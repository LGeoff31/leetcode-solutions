class Solution {
    public int longestSubarray(int[] nums) {
        return Math.max(getLengthOfLongestSubarray(nums, true),
                        getLengthOfLongestSubarray(nums, false));
    }
    public int getLengthOfLongestSubarray(int[] nums, boolean is_left) {
        int n = nums.length;

        //directional updates
        int update = (is_left)? 1: -1;
        int c1 = (is_left)? 0: 1;
        int start = (is_left)? 0: n - 1;

        //ALGORITHM VARIABLES
        int replaced_pos = -1, actual_val = -1;
        int max_length = 1;

        for (int end = start + update; end >= 0 && end < n; end += update) {
            if (nums[end + c1] < nums[end - 1 + c1]) {
                if (replaced_pos == -1) {
                    replaced_pos = end;
                    actual_val = nums[end];
                    nums[end] = nums[end - update];
                } else {
                    start = replaced_pos;
                    replaced_pos = -1;
                    nums[start] = actual_val;
                    end -= update;
                }
            }
            max_length = Math.max(Math.abs(end - start) + 1, max_length);
        }

        if (replaced_pos != -1) nums[replaced_pos] = actual_val;

        return max_length;
    }
}