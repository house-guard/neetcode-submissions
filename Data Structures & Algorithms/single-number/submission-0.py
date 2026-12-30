class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        L = len(nums)
        ans = nums[0]
        for i in range(L):
            if(i==0):
                continue
            ans = ans ^ nums[i]
        return ans