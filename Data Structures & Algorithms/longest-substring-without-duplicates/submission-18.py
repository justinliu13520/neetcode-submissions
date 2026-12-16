class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cur_letters = set()
        longest = 0
        l = 0
        for r in range(len(s)):
            while s[r] in cur_letters:
                cur_letters.remove(s[l])
                l += 1
            cur_letters.add(s[r])
            longest = max(longest,r - l + 1)
        return longest
