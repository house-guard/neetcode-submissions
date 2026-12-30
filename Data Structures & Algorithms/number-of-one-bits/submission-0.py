class Solution:
    def hammingWeight(self, n: int) -> int:
        two = [1]
        for i in range(30):
            now = two[i]
            nex = now*2
            two.append(nex)
        
        ans = 0
        for i in range(31):
            x = two[30-i]
            ans += n//x
            n %= x
        return ans