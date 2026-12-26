class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair ={']':'[', '}':'{', ')':'('}
        for char in s:
            if char in pair.values():
                stack.append(char)
            elif char in pair:
                if not stack or stack.pop() != pair[char]:
                    return False
        return True if len(stack) == 0 else False

            