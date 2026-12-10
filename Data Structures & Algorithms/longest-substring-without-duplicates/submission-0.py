class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, res = 0, 0
        charSet = set()

        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r - l + 1)
        return res



   
#brute force solution is finding maximum length we can form without duplicates with hashset

# sliding windows solution is to increase the l and r pointers, move r by 1 each time and remove from string if letters match.
