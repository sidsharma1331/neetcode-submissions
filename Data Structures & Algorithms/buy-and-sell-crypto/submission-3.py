class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        minbuy = prices[0]
        for sell in prices:
            ans = max(ans, sell - minbuy)
            minbuy = min(minbuy, sell)
        return ans
        