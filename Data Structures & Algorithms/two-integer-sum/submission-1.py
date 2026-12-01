class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = defaultdict(int)
        for i in range(len(nums)):
            if target - nums[i] in s.keys():
                return [s[target-nums[i]], i]
            else:
                s[nums[i]]=i
           