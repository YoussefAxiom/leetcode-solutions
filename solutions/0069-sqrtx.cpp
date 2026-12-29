// Sqrt(x) - binary search on the answer. O(log x).
class Solution {
public:
    int mySqrt(int x) {
        long long low = 0, high = (long long)x;
        while (low < high) {
            long long mid = low + (high - low + 1) / 2;
            if (mid * mid <= x) low = mid;
            else high = mid - 1;
        }
        return (int)low;
    }
};
