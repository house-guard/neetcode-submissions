class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        arr1 = [0]*26
        arr2 = [0]*26
        for i in s:
            dist = ord(i) - ord("a")
            arr1[dist] += 1
        for i in t:
            dist = ord(i) - ord("a")
            arr2[dist] +=1
        ans = True
        for i in range(26):
            if(arr1[i]!=arr2[i]):
                ans = False
        return ans
            