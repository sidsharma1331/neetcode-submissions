class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        d = defaultdict(int) #val:ind
        for i in range(len(nums)):
            t = nums[i]
            # print("before val of t, d", t, d)
            if t in d:
                if i - d[t]<=k:
                    return True
            d[t] = max(i, d[t])
            # print("after val of t, d", t, d)
                
        return False        