class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        charArr = [0] * 28
        for i in range(len(s)):
            charArr[ord(s[i]) - ord('a')]+= 1
            charArr[ord(t[i]) - ord('a')]-= 1
        
        for char in charArr:
            if char != 0:
                return False
        return True