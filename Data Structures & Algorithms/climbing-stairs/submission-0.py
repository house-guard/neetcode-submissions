class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0]*(n+1)
        dp[1]=1
        dp[0]=1
        for i in range(2,n+1):
            pos1=i-1
            pos2=i-2
            dp[i]=dp[pos1]+dp[pos2]
        return dp[n] 