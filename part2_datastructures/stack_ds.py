class Stack:
    """
    Stack implementation using array (list)
    """

    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if not self.stack:
            print("Stack is empty")
            return None
        return self.stack.pop()

    def peek(self):
        if not self.stack:
            return None
        return self.stack[-1]


if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    print(s.pop())
    print(s.peek())