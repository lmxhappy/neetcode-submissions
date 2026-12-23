class MinStack:
    def __init__(self):
        self.stack = []
        self.minValue = []
        

    def push(self, val: int) -> None:
        if not self.stack:
            self.minValue.append(val)
        else:
            self.minValue.append(min(self.minValue[-1], val))
            
        self.stack.append(val)
        
    def pop(self) -> None:
        if len(self.stack) > 0:
            self.stack.pop()
            self.minValue.pop()

    def top(self) -> int:
        if len(self.stack) > 0:
            return self.stack[-1]

    def getMin(self) -> int:
        if len(self.minValue) > 0:
            return self.minValue[-1]

        
