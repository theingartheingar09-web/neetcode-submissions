class Solution:

    def encode(self, strs: List[str]) -> str:
        for i, s in enumerate(strs):
            tmp = list(s)
            tmp.insert(0, f'{len(s)}#')
            strs[i] = "".join(tmp)
        return "".join(strs)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            digit = 0
            while s[i] != '#':
                i += 1
                digit += 1
            word_length = int("".join(s[i-digit: i]))
            res.append(s[i+1: i+1+word_length])
            i += 1 + word_length
        return res
            


        
