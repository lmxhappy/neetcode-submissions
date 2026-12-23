class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {'(': ')', '{': '}', '[': ']'}

        stack = []
        for p in s:
            if stack:
                if stack[-1] in parentheses and parentheses[stack[-1]] == p:
                    stack.pop()
                    continue

            stack.append(p)

        return False if stack else True