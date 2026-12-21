class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = len(prices)
        left = [0]*l
        left[0] = prices[0]
        right = [0]*l
        right[l-1] = prices[l-1]
        ans = 0
        for i in range(1,l):
            left[i] = min(left[i-1], prices[i])
        for i in range(l-2, -1, -1):
            right[i] = max(right[i+1], prices[i])
        for i in range(l):
            if right[i] - left[i]>0:
                ans = max(ans, right[i] - left[i])
        return ans
        