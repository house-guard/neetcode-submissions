class Solution:
    def isHappy(self, n: int) -> bool:
        st = set()
        a,b,c,d = 0,0,0,0
        while(True):
            a = n // 1000
            n %= 1000
            b = n // 100
            n %= 100
            c = n // 10
            n %= 10
            d = n

            n = a*a + b*b + c*c + d*d
            if(n in st):
                return False
            st.add(n)
            if(n==1):
                return True