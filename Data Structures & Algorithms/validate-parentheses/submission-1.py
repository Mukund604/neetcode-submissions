class Solution:
    def isValid(self, s: str) -> bool:
        hashSet = {')' : '(', '}' : '{', ']' : '['}
        stck = []

        for char in s:
            if char not in hashSet:
                stck.append(char)
            else:
                if not stck:
                    return False
                lastParen = stck.pop()
                if lastParen != hashSet[char]:
                    return False
        
        if not stck:
            return True
        else:
            return False