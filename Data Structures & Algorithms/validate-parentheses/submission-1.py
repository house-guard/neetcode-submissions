class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        ans = True
        for i in s:
            if(i=='('):
                st.append(1)
                continue
            elif(i=='{'):
                st.append(2)
                continue
            elif(i=='['):
                st.append(3)
                continue
            
            c = -1
            if(st):
                c = st.pop()

            if(i==')' and c != 1):
                ans = False
            elif(i=='}' and c != 2):
                ans = False
            elif(i==']' and c != 3):
                ans = False
        if(st):
            return False
        else:
            return ans
        