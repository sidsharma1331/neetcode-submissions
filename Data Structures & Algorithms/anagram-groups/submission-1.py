class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        d = defaultdict(list)
        for s in strs:
            t = "".join(sorted(s))
            d[t].append(s)
        for k,v in d.items():
            ans.append(list(v))
        return ans
            

        