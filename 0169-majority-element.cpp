// Majority Element - Boyer-Moore voting. O(n) time, O(1) space.
class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int candidate = 0, balance = 0;
        for (int x : nums) {
            if (balance == 0) candidate = x;
            balance += (x == candidate) ? 1 : -1;
        }
        return candidate;
    }
};
