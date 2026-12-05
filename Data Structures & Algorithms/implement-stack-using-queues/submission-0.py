class MyStack:

    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)
        
    def pop(self) -> int:
        for i in range(len(self.q) - 1): # We need the last value so we keep shifting our queue until that
            self.q.append(self.q.popleft())
        return self.q.popleft() # First value in the queue is the last value in the stack

    def top(self) -> int:
        return self.q[-1]

    def empty(self) -> bool:
        return True if len(self.q) == 0 else False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()