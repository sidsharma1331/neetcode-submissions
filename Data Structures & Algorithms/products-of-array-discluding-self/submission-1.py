class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1]*len(nums)
        t = nums[0]
        for i in range(1,len(nums)):
            left[i] = t
            t*=nums[i]
        t = nums[len(nums) - 1]
        for i in range(len(nums)-2, -1, -1):
            left[i]*=t
            t *=nums[i]
        return left
        