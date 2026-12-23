class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            if c in {'+', '-', '*', '/'}:
                num2 = int(stack.pop())
                num1 = int(stack.pop())

                if c == '+':
                    result = num1 + num2
                elif c == '-':
                    result = num1 - num2
                elif c == '*':
                    result = num1 * num2
                else:
                    result = int(num1 / num2)
                
                stack.append(result)
            else:
                stack.append(int(c))

        return stack[-1]
        