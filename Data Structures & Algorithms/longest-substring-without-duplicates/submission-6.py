class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        count = 0
        i = 0

        for j in range(len(s)):
            while s[j] in charSet:
                charSet.remove(s[i])
                i += 1
            charSet.add(s[j])
            count = max(count, j - i + 1)

        return count