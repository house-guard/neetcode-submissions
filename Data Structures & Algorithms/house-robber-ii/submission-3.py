class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        if(n==1):
            return nums[0]
        if(n==2):
            return max(nums[0],nums[1])

        dp = [[0 for _ in range(2)]for _ in range(n+1)]
        dp[0][0]=nums[0]
        dp[1][0]=nums[0]
        dp[1][1]=nums[1]

        for i in range(2,n-1):
            dp[i][0]=max(nums[i]+dp[i-2][0],dp[i-1][0])
            dp[i][1]=max(nums[i]+dp[i-2][1],dp[i-1][1])
        dp[n-1][1]=max(nums[n-1]+dp[n-3][1],dp[n-2][1])
        dp[n-1][0]=dp[n-2][0]
        ans = max(dp[n-1][1],dp[n-1][0])
        return ans