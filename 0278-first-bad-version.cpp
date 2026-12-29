// First Bad Version - binary search on a predicate. O(log n).
// The judge provides bool isBadVersion(int).
class Solution {
public:
    int firstBadVersion(int n) {
        long long low = 1, high = n;  // long long: (low + high) can overflow int
        while (low < high) {
            long long mid = low + (high - low) / 2;
            if (isBadVersion((int)mid)) high = mid;
            else low = mid + 1;
        }
        return (int)low;
    }
};
