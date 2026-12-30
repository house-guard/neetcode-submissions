class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []
        for i in range(n+1):
            temp = 0
            for j in range(11):
                if((1 << j) & i):
                    temp += 1
            ans.append(temp)
        return ans
