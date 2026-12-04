class MinStack:

    def __init__(self):
       self.stack=[]
       self.minstack=[]

    def push(self, value: int) -> None:
        self.stack.append(value)
        min_value=min(value,self.minstack[-1] if self.minstack else value)
        self.minstack.append(min_value)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
               
