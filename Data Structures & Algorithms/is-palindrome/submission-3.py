class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = list(s.lower())
        i = 0
        while i < len(s):
            if s[i].isalnum():
                i+=1
                continue
            else:
                s.remove(s[i])
        print(s)
        for i in range(len(s)//2):
            if s[i] != s[(i+1)*(-1)]:
                return False
        return True
            
        