// Intersection of Two Arrays - set of the smaller side. O(n + m) time.
class Solution {
public:
    vector<int> intersection(vector<int>& nums1, vector<int>& nums2) {
        unordered_set<int> a(nums1.begin(), nums1.end());
        unordered_set<int> result;
        for (int x : nums2)
            if (a.count(x)) result.insert(x);
        return vector<int>(result.begin(), result.end());
    }
};
