class Solution:
    def check(self, s, strs):
        for st in strs:
            if not st.startswith(s):
                return False
        return True


    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        low = 0
        high = min(len(s) for s in strs)
        s = strs[0]
        print("low, high, s", low, high, s)
        while low <= high:
            mid = (low + high)//2
            print("mid", mid)
            if self.check(s[:mid], strs[1:]):
                low = mid+1
            else:
                high = mid-1
        return s[:high]

        