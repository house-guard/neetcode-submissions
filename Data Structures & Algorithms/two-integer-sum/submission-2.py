class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = [0,0]
        l = len(nums)
        mp = {}
        for i in range(l):
            mp.setdefault(nums[i],[]).append(i)
        for i in mp:
            rem = target - i
            idx1 = mp[i][0]
            idx2 = -1
            if(rem!=i):
                if(rem in mp):
                    idx2=mp[rem][0]
            else:
                if(len(mp[rem])>=2):
                    idx2=mp[rem][1]
            if(idx2!=-1):
                ans[0]=idx1
                ans[1]=idx2
                break
        return ans
