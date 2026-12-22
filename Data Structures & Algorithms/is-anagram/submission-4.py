from array import array
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        Count = array("i", [0]) * 26
        for i in range(len(s)):
            Count[ord(s[i])-97] += 1
            Count[ord(t[i])-97] -= 1
        for i in range (26):
            if Count[i] != 0:
                return False
        return True
        
