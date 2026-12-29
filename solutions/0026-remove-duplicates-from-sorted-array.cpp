// Remove Duplicates from Sorted Array - write index. O(n) time, O(1) space.
class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        if (nums.empty()) return 0;
        int write = 1;
        for (int read = 1; read < (int)nums.size(); ++read)
            if (nums[read] != nums[write - 1]) nums[write++] = nums[read];
        return write;
    }
};
