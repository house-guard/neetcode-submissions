class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [1e6]*(n+1)
        dp[0]=0
        dp[1]=0
        for i in range (2,n+1):
            c1=dp[i-1]+cost[i-1]
            c2=dp[i-2]+cost[i-2]
            dp[i]=min(c1,c2)
        return dp[n]