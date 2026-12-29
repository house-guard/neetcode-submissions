class Solution:
    def isPalindrome(self, s: str) -> bool:
        import string
        ans = True
        sl = s.lower()
        t = ""
        alp = string.ascii_lowercase
        alp += "0123456789"
        for i in sl:
            for j in alp:
                if(i==j):
                    t += i
        L = len(t)
        for i in range(L):
            if(t[i]!=t[L-1-i]):
                ans = False
        return ans