// Climbing Stairs - Fibonacci with two rolling values. O(n) time, O(1) space.
class Solution {
public:
    int climbStairs(int n) {
        int a = 1, b = 1;  // ways to reach step 0 and step 1
        for (int i = 2; i <= n; ++i) {
            int next = a + b;
            a = b;
            b = next;
        }
        return b;
    }
};
