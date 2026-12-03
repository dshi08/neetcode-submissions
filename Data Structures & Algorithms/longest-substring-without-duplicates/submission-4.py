class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        longest = 0
        i = 0

        for j in range(len(s)):
            char = s[j]
            if char in seen and seen[char] >= i:
                i = seen[char] + 1
            
            seen[char] = j
            longest = max(longest, j - i + 1)

        return longest