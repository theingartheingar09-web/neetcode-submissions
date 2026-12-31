class Solution:

    def encode(self, strs: List[str]) -> str:
        for i, s in enumerate(strs):
            count = len(s)
            tmp = f'{count}#' + s
            strs[i] = tmp
        return "".join(strs)
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[i] != '#':
                i += 1
            count = int(s[j:i])
            res.append(s[i+1:i+1+count])
            i += 1+count
        return res
                