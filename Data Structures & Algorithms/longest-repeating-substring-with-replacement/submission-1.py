class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxcount = 0
        totalcount = 0
        l = 0
        d = {} #num : count
        res = 0
        for r in range(len(s)):
            # print("val of r",r)            
            d[s[r]]=1 + d.get(s[r],0)
            # print("val of d", d)
            maxcount = max(maxcount, d[s[r]])
            totalcount = r - l+1
            # print("value of maxcount, totalcount", maxcount, totalcount)
            while l < r and totalcount - maxcount > k:
                print("value of l, s[l]", l, s[l])
                d[s[l]]-=1
                l+=1
                totalcount = r-l+1
                # print("value of d after removal", d)
            res = max(res, r-l+1)
            # print("value of res", res)
        return res
