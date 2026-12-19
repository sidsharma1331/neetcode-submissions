class Solution:
    def pal(self, s):
        i = 0
        j = len(s)-1
        while i<j:
            if s[i]!=s[j]:
                return False
            i+=1
            j-=1
        return True

    def validPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1
        while i<j:
            if s[i]!=s[j]:
                return self.pal(s[i+1:j+1]) or self.pal(s[i:j])
            i+=1
            j-=1
        return True      