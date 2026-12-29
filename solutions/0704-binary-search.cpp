// Binary Search - half-open interval, the invariant written once. O(log n).
class Solution {
public:
    int search(vector<int>& nums, int target) {
        int low = 0, high = (int)nums.size();  // answer in [low, high)
        while (low < high) {
            int mid = low + (high - low) / 2;
            if (nums[mid] == target) return mid;
            if (nums[mid] < target) low = mid + 1;
            else high = mid;
        }
        return -1;
    }
};
