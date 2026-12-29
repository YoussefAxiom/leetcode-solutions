// Maximum Subarray - Kadane, starting from the first element (the bug the
// stresslab demo catches is starting from zero). O(n) time, O(1) space.
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int best = nums[0], current = nums[0];
        for (int i = 1; i < (int)nums.size(); ++i) {
            current = max(nums[i], current + nums[i]);
            best = max(best, current);
        }
        return best;
    }
};
