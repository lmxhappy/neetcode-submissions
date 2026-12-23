class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {'(': ')', '{': '}', '[': ']'}

        stack = []
        for p in s:
            if p in parentheses:
                stack.append(p)
            else:
                if stack and parentheses[stack[-1]] == p:
                    stack.pop()
                else:
                    return False
        return not stack