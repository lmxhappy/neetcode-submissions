class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = [(target - p) / s for p, s in zip(position, speed)]
        cars = sorted(zip(position, times))
        stack = []
        for _, t in cars:
            while stack and t >= stack[-1]:
                stack.pop()
           
            stack.append(t)

        return len(stack)

    
