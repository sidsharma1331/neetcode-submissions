class Solution:
    def trap(self, height: List[int]) -> int:
        l = len(height)
        left = [0]*l
        left[0] = height[0]
        right = [0]*l
        right[l-1]=height[l-1]
        ans=0
        for i in range(1,l):
            left[i]=(max(left[i-1], height[i]))
        for j in range(l-2,-1,-1):
            right[j] = (max(height[j], right[j+1]))
        for i in range(1,l-1):
            if height[i] < min(left[i], right[i]):
                ans+=min(left[i], right[i]) - height[i]
        return ans

        