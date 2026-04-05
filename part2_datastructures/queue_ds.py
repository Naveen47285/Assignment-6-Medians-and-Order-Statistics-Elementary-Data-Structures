class Queue:
    """
    Queue implementation using list
    """

    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        self.queue.append(value)

    def dequeue(self):
        if not self.queue:
            print("Queue is empty")
            return None
        return self.queue.pop(0)  # simple but O(n)

    def front(self):
        if not self.queue:
            return None
        return self.queue[0]


if __name__ == "__main__":
    q = Queue()
    q.enqueue(10)
    q.enqueue(20)
    print(q.dequeue())
    print(q.front())