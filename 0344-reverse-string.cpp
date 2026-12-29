// Reverse String - swap from both ends. O(n) time, O(1) space.
class Solution {
public:
    void reverseString(vector<char>& s) {
        for (size_t i = 0, j = s.size(); i + 1 < j; ++i, --j) swap(s[i], s[j - 1]);
    }
};
