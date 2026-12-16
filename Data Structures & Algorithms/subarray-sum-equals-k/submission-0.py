class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        sub_sum = 0
        precheck = 0
        d = defaultdict(int)
        d[0] = 1
        for num in nums:
            sub_sum+=num
            precheck = sub_sum - k
            if precheck in d:
                res+=d[precheck]
            d[sub_sum]+=1         
        return res