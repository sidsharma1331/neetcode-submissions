class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = len(s)
        if l==0:
            return 0
        i = 0 
        sub = set()
        sub.add(s[0])
        ans = 1
        for j in range(1,l):
            if s[j] in sub:
                while s[j] in sub and i<j:
                    sub.remove(s[i])
                    i+=1
            sub.add(s[j])
            ans = max(ans, j-i+1)
        return ans

        