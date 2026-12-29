// Implement Queue using Stacks - in and out stacks, amortised O(1).
class MyQueue {
    stack<int> in, out;
    void refill() {
        if (out.empty())
            while (!in.empty()) { out.push(in.top()); in.pop(); }
    }
public:
    MyQueue() {}
    void push(int x) { in.push(x); }
    int pop() { refill(); int v = out.top(); out.pop(); return v; }
    int peek() { refill(); return out.top(); }
    bool empty() { return in.empty() && out.empty(); }
};
