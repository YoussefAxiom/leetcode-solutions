// Squares of a Sorted Array - merge from both ends. O(n) time, O(n) space.
class Solution {
public:
    vector<int> sortedSquares(vector<int>& nums) {
        int n = (int)nums.size();
        vector<int> result(n);
        int i = 0, j = n - 1;
        for (int k = n - 1; k >= 0; --k) {
            if (abs(nums[i]) > abs(nums[j])) result[k] = nums[i] * nums[i++];
            else result[k] = nums[j] * nums[j--];
        }
        return result;
    }
};
