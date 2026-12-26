class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2:
            return False
        stack = []
        pair ={']':'[', '}':'{', ')':'('}
        for char in s:
            if char in '({[':
                stack.append(char)
            elif not stack or stack.pop() != pair[char]:
                    return False
        return not stack

            