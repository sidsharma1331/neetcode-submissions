class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        base = strs[0]
        for s in strs[1:]:
            while not s.startswith(base) and len(base)>0:
                base = base[:len(base)-1]
        return base
        