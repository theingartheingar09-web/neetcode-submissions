from array import array
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        Count = array("i", [0]) * 26
        for i in s:
            Count[ord(i)-97] += 1
        for i in t:
            Count[ord(i)-97] -= 1
        for i in range (26):
            if Count[i] != 0:
                return False
        return True
        
