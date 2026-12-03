
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        length = len(s1)
        s1_counts = {}
        s2_counts = {}
        
        for let in s1:
            s1_counts[let] = s1_counts.get(let, 0) + 1

        have = 0
        for i in range(len(s2)):
            if have < length:
                if have == 0:
                    first_char = s2[i]
                s2_counts[s2[i]] = s2_counts.get(s2[i], 0) + 1
            else:
                if s2_counts[first_char] == 1:
                    del s2_counts[first_char]
                else:
                    s2_counts[first_char] -= 1 
                s2_counts[s2[i]] = s2_counts.get(s2[i], 0) + 1
                have -= 1
                first_char = s2[i + 1 - length]
            have += 1

            if s1_counts == s2_counts:
                return True
        return False
        


        
        
        
            
