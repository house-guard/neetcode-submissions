class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()
        ans = False
        for i in nums:
            if(i in s):
                ans = True
            else:
                s.add(i)
        return(ans)        