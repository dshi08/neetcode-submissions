class Solution:
    def minWindow(self, s: str, t: str) -> str:

        min_len = float('inf')
        best_range = (0,0)
        left = 0
        t_counts = {}
        s_counts = {}
        for char in t:
            t_counts[char] = t_counts.get(char, 0) + 1
        have = 0
        need = len(t_counts)
        
        for right in range(len(s)):
            char = s[right]
            if char in t_counts:
                s_counts[char] = s_counts.get(char, 0) + 1
                if s_counts[char] == t_counts[char]:
                    have += 1
            while have == need:
                cleave = s[left]
                if (right - left + 1) < min_len:
                    min_len = right - left + 1
                    best_range = (left, right)
                if cleave in s_counts:
                    if s_counts[cleave] == t_counts[cleave]:
                        have -= 1
                    s_counts[cleave] -= 1
                left += 1
        l, r = best_range
        return s[l : r + 1] if min_len != float("inf") else ""
            