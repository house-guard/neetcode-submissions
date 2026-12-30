class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        L = len(nums)
        total = L*(L+1)//2
        now = 0
        for i in range(L):
            now += nums[i]
        return total-now