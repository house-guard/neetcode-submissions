class Solution:
    def reverseBits(self, n: int) -> int:
        two = 1
        ans = 0
        for i in range(31):
            two *= 2
        for i in range(32):
            if((1 << i) & n):
                ans += two
            two //= 2
        return ans