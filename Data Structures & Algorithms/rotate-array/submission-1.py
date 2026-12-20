class Solution:
    def rev(self, n):
        return n[::-1]
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l = len(nums)
        k = k%l
        nums[l-k:l] = self.rev(nums[l-k:l])
        nums[:l-k] = self.rev(nums[:l-k])
        nums[:] = self.rev(nums[:])
            