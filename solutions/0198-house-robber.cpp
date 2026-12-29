// House Robber - take or skip, two rolling values. O(n) time, O(1) space.
class Solution {
public:
    int rob(vector<int>& nums) {
        int skip = 0, take = 0;
        for (int money : nums) {
            int new_take = skip + money;
            skip = max(skip, take);
            take = new_take;
        }
        return max(skip, take);
    }
};
