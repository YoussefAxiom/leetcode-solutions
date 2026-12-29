# leetcode-solutions

25 LeetCode problems solved in C++17, each with the invariant and the complexity written above the code, and every one compiled
and checked against its own test cases before being submitted. All 25 are accepted on the site:
[leetcode.com/u/YoussefAxiom](https://leetcode.com/u/YoussefAxiom/) — 26 problems solved, 30 submissions, 86.67% acceptance.

```bash
make        # compiles all 25 solutions and runs the checks
```

CI runs the same command on every push, so a solution that stops compiling is caught immediately.

## Index

| # | problem | technique | time | space |
| --- | --- | --- | --- | --- |
| 1 | Two Sum | hash map | O(n) | O(n) |
| 20 | Valid Parentheses | stack | O(n) | O(n) |
| 21 | Merge Two Sorted Lists | dummy head, splice | O(n+m) | O(1) |
| 26 | Remove Duplicates from Sorted Array | write index | O(n) | O(1) |
| 35 | Search Insert Position | lower bound | O(log n) | O(1) |
| 53 | Maximum Subarray | Kadane | O(n) | O(1) |
| 58 | Length of Last Word | backwards scan | O(n) | O(1) |
| 69 | Sqrt(x) | binary search on the answer | O(log x) | O(1) |
| 70 | Climbing Stairs | rolling Fibonacci | O(n) | O(1) |
| 118 | Pascal's Triangle | build rows from the previous | O(n²) | O(n²) |
| 121 | Best Time to Buy and Sell Stock | running minimum | O(n) | O(1) |
| 125 | Valid Palindrome | two pointers, filtered | O(n) | O(1) |
| 136 | Single Number | XOR | O(n) | O(1) |
| 155 | Min Stack | stack of (value, min) | O(1) | O(n) |
| 169 | Majority Element | Boyer-Moore | O(n) | O(1) |
| 198 | House Robber | take or skip | O(n) | O(1) |
| 217 | Contains Duplicate | hash set | O(n) | O(n) |
| 232 | Implement Queue using Stacks | two stacks | amortised O(1) | O(n) |
| 242 | Valid Anagram | frequency array | O(n) | O(1) |
| 278 | First Bad Version | binary search on a predicate | O(log n) | O(1) |
| 283 | Move Zeroes | stable partition | O(n) | O(1) |
| 344 | Reverse String | swap ends | O(n) | O(1) |
| 349 | Intersection of Two Arrays | set | O(n+m) | O(n) |
| 704 | Binary Search | half-open interval | O(log n) | O(1) |
| 977 | Squares of a Sorted Array | merge from the ends | O(n) | O(n) |

## How the checks work

`make_tests.py` takes each solution file, wraps it in a harness with the standard headers, a `ListNode` definition and a stub `isBadVersion`, appends hand-written cases (including the edge cases the problem statement warns about: empty input, all-negative arrays, `INT_MAX` square roots, the overflow case in First Bad Version), then compiles and runs it. It prints one line per problem and exits non-zero if anything fails.

```
$ make
ok  0001-two-sum: 3 checks, 0 failures
ok  0020-valid-parentheses: 7 checks, 0 failures
...
25 passed, 0 failed
```

## Note on the code style

The solutions are written in the shape LeetCode expects (`class Solution`), so they can be pasted back into the judge. Everything else, the harness and the reasoning, is here in the repo.

## License

MIT

---

## بالعربي

**٢٥ مسألة LeetCode بحلول C++17.**

كل حل مكتوب فوقه الفكرة والتعقيد، وكلهم بيتصرّفوا ويتشغّلوا على حالات اختبار مكتوبة بإيدي قبل أي إرسال:

```bash
make
```

`make_tests.py` بياخد كل ملف، يلفّه في harness فيه الهيدرز و`ListNode` و`isBadVersion`، يضيف حالات الاختبار (بما فيها الحالات اللي بيحذر منها السؤال: مصفوفة فاضية، كل الأرقام سالبة، جذر `INT_MAX`، وحالة الـoverflow في First Bad Version)، وبعدين يصرّف ويشغّل. أي فشل بيرجّع exit code غير صفر، والـCI بيشغّل نفس الأمر.

**الترتيب اللي اتحلّت بيه:** hashing وعدّ → strings وstack → arrays وtwo pointers → binary search → DP وlinked lists.

## License

MIT

## Interview question

**Every solution here is checked by hand-written cases. What kind of bug survives that, and what would catch it?**

A bug that needs an input nobody thought of - a case outside the edge cases the problem statement warns about. Hand-written cases pin the boundary conditions you already understand; they cannot find the one you do not. What catches that class is a brute-force cross-check on random small inputs (differential testing), which is exactly what cpp-stress-lab in this account does for competitive solutions.
