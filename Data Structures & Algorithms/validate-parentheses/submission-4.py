class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char in '([{':
                stack.append(char)
            elif stack:
                complete = stack.pop() + char
                if complete == '()' or complete == '[]' or complete == '{}':
                    continue
                else:
                    return False
            else:
                return False
        return True if not stack else False