// Length of Last Word - walk backwards. O(n) time, O(1) space.
class Solution {
public:
    int lengthOfLastWord(string s) {
        int i = (int)s.size() - 1, length = 0;
        while (i >= 0 && s[i] == ' ') --i;
        while (i >= 0 && s[i] != ' ') { ++length; --i; }
        return length;
    }
};
