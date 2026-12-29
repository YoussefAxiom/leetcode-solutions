// Best Time to Buy and Sell Stock - running minimum. O(n) time, O(1) space.
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int cheapest = INT_MAX, best = 0;
        for (int price : prices) {
            cheapest = min(cheapest, price);
            best = max(best, price - cheapest);
        }
        return best;
    }
};
