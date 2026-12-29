class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0,len(nums)
        half = (l+r)//2

        while(l+1!=r):
            if(nums[half] > target):
                r = half
            else:
                l = half
            half = (l+r)//2

        if(nums[half]!=target):
            return -1
        else:
            return half