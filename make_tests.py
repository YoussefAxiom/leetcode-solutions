import pathlib, subprocess, sys

HEADER = r'''
#include <bits/stdc++.h>
using namespace std;
struct ListNode { int val; ListNode *next; ListNode(int x=0): val(x), next(nullptr) {} };
static int bad_from = 0;
bool isBadVersion(int v) { return v >= bad_from; }
static int checks = 0, failures = 0;
#define CHECK(cond) do { ++checks; if(!(cond)) { ++failures; cerr << "FAIL " << __FILE__ << ":" << __LINE__ << " " #cond "\n"; } } while(0)
'''

TESTS = {
"0001-two-sum": r'''
int main(){ Solution s; vector<int> a{2,7,11,15}; auto r=s.twoSum(a,9); sort(r.begin(),r.end()); CHECK((r==vector<int>{0,1}));
 vector<int> b{3,2,4}; auto r2=s.twoSum(b,6); sort(r2.begin(),r2.end()); CHECK((r2==vector<int>{1,2}));
 vector<int> c{3,3}; auto r3=s.twoSum(c,6); sort(r3.begin(),r3.end()); CHECK((r3==vector<int>{0,1}));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0217-contains-duplicate": r'''
int main(){ Solution s; vector<int> a{1,2,3,1}; CHECK(s.containsDuplicate(a)); vector<int> b{1,2,3,4}; CHECK(!s.containsDuplicate(b)); vector<int> c{}; CHECK(!s.containsDuplicate(c));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0242-valid-anagram": r'''
int main(){ Solution s; CHECK(s.isAnagram("anagram","nagaram")); CHECK(!s.isAnagram("rat","car")); CHECK(s.isAnagram("a","a")); CHECK(!s.isAnagram("ab","a"));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0169-majority-element": r'''
int main(){ Solution s; vector<int> a{3,2,3}; CHECK(s.majorityElement(a)==3); vector<int> b{2,2,1,1,1,2,2}; CHECK(s.majorityElement(b)==2); vector<int> c{6}; CHECK(s.majorityElement(c)==6);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0136-single-number": r'''
int main(){ Solution s; vector<int> a{4,1,2,1,2}; CHECK(s.singleNumber(a)==4); vector<int> b{2,2,1}; CHECK(s.singleNumber(b)==1); vector<int> c{1}; CHECK(s.singleNumber(c)==1);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0349-intersection-of-two-arrays": r'''
int main(){ Solution s; vector<int> a{1,2,2,1}, b{2,2}; auto r=s.intersection(a,b); sort(r.begin(),r.end()); CHECK((r==vector<int>{2}));
 vector<int> c{4,9,5}, d{9,4,9,8,4}; auto r2=s.intersection(c,d); sort(r2.begin(),r2.end()); CHECK((r2==vector<int>{4,9}));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0020-valid-parentheses": r'''
int main(){ Solution s; CHECK(s.isValid("()")); CHECK(s.isValid("()[]{}")); CHECK(!s.isValid("(]")); CHECK(!s.isValid("([)]")); CHECK(s.isValid("{[]}")); CHECK(!s.isValid("(")); CHECK(s.isValid(""));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0125-valid-palindrome": r'''
int main(){ Solution s; CHECK(s.isPalindrome("A man, a plan, a canal: Panama")); CHECK(!s.isPalindrome("race a car")); CHECK(s.isPalindrome(" ")); CHECK(s.isPalindrome("0P" )==false);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0344-reverse-string": r'''
int main(){ Solution s; vector<char> a{'h','e','l','l','o'}; s.reverseString(a); CHECK((a==vector<char>{'o','l','l','e','h'})); vector<char> b{'H','a','n','n','a','h'}; s.reverseString(b); CHECK((b==vector<char>{'h','a','n','n','a','H'}));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0058-length-of-last-word": r'''
int main(){ Solution s; CHECK(s.lengthOfLastWord("Hello World")==5); CHECK(s.lengthOfLastWord("   fly me   to   the moon  ")==4); CHECK(s.lengthOfLastWord("luffy is still joyboy")==6); CHECK(s.lengthOfLastWord("a")==1);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0232-implement-queue-using-stacks": r'''
int main(){ MyQueue q; q.push(1); q.push(2); CHECK(q.peek()==1); CHECK(q.pop()==1); CHECK(!q.empty()); CHECK(q.pop()==2); CHECK(q.empty());
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0155-min-stack": r'''
int main(){ MinStack st; st.push(-2); st.push(0); st.push(-3); CHECK(st.getMin()==-3); st.pop(); CHECK(st.top()==0); CHECK(st.getMin()==-2);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0026-remove-duplicates-from-sorted-array": r'''
int main(){ Solution s; vector<int> a{1,1,2}; int k=s.removeDuplicates(a); CHECK(k==2); CHECK(a[0]==1&&a[1]==2);
 vector<int> b{0,0,1,1,1,2,2,3,3,4}; k=s.removeDuplicates(b); CHECK(k==5); CHECK((vector<int>(b.begin(),b.begin()+5)==vector<int>{0,1,2,3,4}));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0283-move-zeroes": r'''
int main(){ Solution s; vector<int> a{0,1,0,3,12}; s.moveZeroes(a); CHECK((a==vector<int>{1,3,12,0,0})); vector<int> b{0}; s.moveZeroes(b); CHECK((b==vector<int>{0})); vector<int> c{1}; s.moveZeroes(c); CHECK((c==vector<int>{1}));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0977-squares-of-a-sorted-array": r'''
int main(){ Solution s; vector<int> a{-4,-1,0,3,10}; CHECK((s.sortedSquares(a)==vector<int>{0,1,9,16,100})); vector<int> b{-7,-3,2,3,11}; CHECK((s.sortedSquares(b)==vector<int>{4,9,9,49,121}));
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0053-maximum-subarray": r'''
int main(){ Solution s; vector<int> a{-2,1,-3,4,-1,2,1,-5,4}; CHECK(s.maxSubArray(a)==6); vector<int> b{-1}; CHECK(s.maxSubArray(b)==-1); vector<int> c{-2,-1}; CHECK(s.maxSubArray(c)==-1); vector<int> d{5,4,-1,7,8}; CHECK(s.maxSubArray(d)==23);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0121-best-time-to-buy-and-sell-stock": r'''
int main(){ Solution s; vector<int> a{7,1,5,3,6,4}; CHECK(s.maxProfit(a)==5); vector<int> b{7,6,4,3,1}; CHECK(s.maxProfit(b)==0); vector<int> c{2,4,1}; CHECK(s.maxProfit(c)==2);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0118-pascals-triangle": r'''
int main(){ Solution s; auto r=s.generate(5); CHECK(r.size()==5); CHECK((r[0]==vector<int>{1})); CHECK((r[2]==vector<int>{1,2,1})); CHECK((r[4]==vector<int>{1,4,6,4,1})); CHECK(s.generate(1).size()==1);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0704-binary-search": r'''
int main(){ Solution s; vector<int> a{-1,0,3,5,9,12}; CHECK(s.search(a,9)==4); CHECK(s.search(a,2)==-1); vector<int> b{5}; CHECK(s.search(b,5)==0);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0035-search-insert-position": r'''
int main(){ Solution s; vector<int> a{1,3,5,6}; CHECK(s.searchInsert(a,5)==2); CHECK(s.searchInsert(a,2)==1); CHECK(s.searchInsert(a,7)==4); CHECK(s.searchInsert(a,0)==0);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0278-first-bad-version": r'''
int main(){ Solution s; bad_from=4; CHECK(s.firstBadVersion(5)==4); bad_from=1; CHECK(s.firstBadVersion(1)==1); bad_from=1702766719; CHECK(s.firstBadVersion(2126753390)==1702766719);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0069-sqrtx": r'''
int main(){ Solution s; CHECK(s.mySqrt(4)==2); CHECK(s.mySqrt(8)==2); CHECK(s.mySqrt(0)==0); CHECK(s.mySqrt(1)==1); CHECK(s.mySqrt(2147395599)==46339);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0070-climbing-stairs": r'''
int main(){ Solution s; CHECK(s.climbStairs(1)==1); CHECK(s.climbStairs(2)==2); CHECK(s.climbStairs(3)==3); CHECK(s.climbStairs(45)==1836311903);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0198-house-robber": r'''
int main(){ Solution s; vector<int> a{1,2,3,1}; CHECK(s.rob(a)==4); vector<int> b{2,7,9,3,1}; CHECK(s.rob(b)==12); vector<int> c{2,1,1,2}; CHECK(s.rob(c)==4);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
"0021-merge-two-sorted-lists": r'''
int main(){ Solution s; ListNode* a=new ListNode(1); a->next=new ListNode(2); a->next->next=new ListNode(4);
 ListNode* b=new ListNode(1); b->next=new ListNode(3); b->next->next=new ListNode(4);
 ListNode* m=s.mergeTwoLists(a,b); vector<int> got; for(ListNode* p=m;p;p=p->next) got.push_back(p->val); CHECK((got==vector<int>{1,1,2,3,4,4}));
 CHECK(s.mergeTwoLists(nullptr,nullptr)==nullptr);
 ListNode* only=new ListNode(0); CHECK(s.mergeTwoLists(only,nullptr)->val==0);
 cout << checks << " checks, " << failures << " failures\n"; return failures?1:0; }''',
}

root = pathlib.Path(__file__).parent / "solutions"
out = pathlib.Path("/tmp/lc-build"); out.mkdir(exist_ok=True)
ok = fail = 0
for name, body in TESTS.items():
    src = (root / f"{name}.cpp").read_text()
    main_start = body.index("int main")
    harness = body[:main_start] if body[:main_start].strip() else ""
    # strip leading blank line
    code = HEADER + src + "\n" + body
    path = out / f"{name}.cpp"
    path.write_text(code)
    exe = out / name
    r = subprocess.run(["g++","-std=c++17","-O2","-w","-o",str(exe),str(path)], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"COMPILE FAIL {name}\n{r.stderr[:600]}"); fail += 1; continue
    run = subprocess.run([str(exe)], capture_output=True, text=True)
    status = "ok " if run.returncode == 0 else "FAIL"
    if run.returncode == 0: ok += 1
    else: fail += 1
    print(f"{status} {name}: {run.stdout.strip()} {run.stderr.strip()[:300]}")
print(f"\n{ok} passed, {fail} failed")
sys.exit(1 if fail else 0)
