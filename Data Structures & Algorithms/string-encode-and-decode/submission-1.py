class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res += str(len(s)) + "#" + s
        return res
        

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            delimiter_idx = s.find("#", i)
            length = int(s[i:delimiter_idx])
            word_start = delimiter_idx + 1
            word_end = word_start + length
            res.append(s[word_start:word_end])
            i = word_end
        return res



