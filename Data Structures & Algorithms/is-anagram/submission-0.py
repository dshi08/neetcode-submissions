class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_seen = {}
        for letter in s:
            if letter in s_seen:
                s_seen[letter] += 1
            else:
                s_seen[letter] = 0

        t_seen = {}
        for letter in t:
            if letter in t_seen:
                t_seen[letter] += 1
            else:
                t_seen[letter] = 0
            
        return s_seen == t_seen