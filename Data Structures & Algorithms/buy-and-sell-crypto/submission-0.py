class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mx = 0
        L = len(prices)
        ans = 0
        for i in range(L):
            now = prices[L-1-i]
            profit = mx - now
            mx = max(mx,now)
            ans = max(profit,ans)
        return ans