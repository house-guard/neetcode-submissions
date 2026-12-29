class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        ans = []
        L = len(digits)
        x = 1
        for i in range(L):
            num = digits[L-1-i]
            num += x
            if(num==10):
                x = 1
                ans.insert(0,0)
            else:
                x = 0
                ans.insert(0,num)
        if(x==1):
            ans.insert(0,1)
        return ans