class Solution:
    def isOpen(self, char : str) -> bool:
        openBracket = ['(', '[', '{']
        if char in openBracket:
            return True
        return False

    def isMatching(self, open : str, close : str) -> bool:
        print(open, close)
        if open == '(' and close == ')':
            return True
        elif open == '[' and close == ']':
            return True
        elif open == '{' and close == '}':
            return True
        else:
            return False

    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            bracketType = self.isOpen(char)
            if bracketType:
                stack.append(char)
            else:
                if not stack:
                    return False
                topElement = stack.pop()
                if not self.isMatching(topElement, char):
                    return False
        if stack:
            return False
        return True
                    

            