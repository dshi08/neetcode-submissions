class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for o in tokens:
            if o not in "+-*/":
                stack.append(int(o))
            elif o == '+':
                b = stack.pop()
                a = stack.pop()
                stack.append(a+b)
            elif o == '-':
                b = stack.pop()
                a = stack.pop()
                stack.append(a-b)
            elif o == '*':
                b = stack.pop()
                a = stack.pop()
                stack.append(a*b)
            elif o == '/':
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a/b))
        
        return stack[-1]