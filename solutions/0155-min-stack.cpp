// Min Stack - every node remembers the minimum below it. O(1) per operation.
class MinStack {
    stack<pair<int, int>> data;  // (value, minimum so far)
public:
    MinStack() {}
    void push(int val) {
        int current_min = data.empty() ? val : min(val, data.top().second);
        data.push({val, current_min});
    }
    void pop() { data.pop(); }
    int top() { return data.top().first; }
    int getMin() { return data.top().second; }
};
