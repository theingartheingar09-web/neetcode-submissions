class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        Count = [0] * 26
        for i in s:
            Count[ord(i)-97] += 1
        for i in t:
            Count[ord(i)-97] -= 1
        for i in Count:
            if i != 0:
                return False
        return True