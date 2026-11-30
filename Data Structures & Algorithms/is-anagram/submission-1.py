class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sLen, tLen = len(s), len(t)
        
        if sLen != tLen:
            return False
        
        sHash = {}
        tHash = {}

        for char in s:
            if char in sHash:
                sHash[char] += 1
            else:
                sHash[char] = 1

        for char in t:
            if char in tHash:
                tHash[char] += 1
            else:
                tHash[char] = 1
        return sHash == tHash