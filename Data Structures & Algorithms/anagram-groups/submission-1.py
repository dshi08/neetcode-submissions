class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        LoL = []
        seen = {}
        i = -1
        for s in strs:
            sort = "".join(sorted(s))
            if sort in seen:
                LoL[seen[sort]].append(s)
            else:
                i += 1
                seen[sort] = i
                LoL.append([s])
        return LoL