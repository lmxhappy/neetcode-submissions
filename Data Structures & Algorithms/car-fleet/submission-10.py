class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = [(target - p) / s for p, s in zip(position, speed)]
        cars = sorted(zip(position, times))
        stack = []
        for c in cars:
            if stack and c[1] >= stack[-1][1]:
                while stack and c[1] >= stack[-1][1]:
                    stack.pop()
           
            stack.append(c)

        return len(stack)

    
