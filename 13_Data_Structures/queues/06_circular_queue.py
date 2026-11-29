# Circular Queue implementation

class CircularQueue:

    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    # Insert element
    def enqueue(self, value):

        if (self.rear + 1) % self.size == self.front:
            print("Queue is full")

        else:
            if self.front == -1:
                self.front = 0

            self.rear = (self.rear + 1) % self.size
            self.queue[self.rear] = value

    # Remove element
    def dequeue(self):

        if self.front == -1:
            print("Queue is empty")

        else:
            removed = self.queue[self.front]
            self.queue[self.front] = None

            if self.front == self.rear:
                self.front = -1
                self.rear = -1

            else:
                self.front = (self.front + 1) % self.size

            print("Removed:", removed)

    # Display queue
    def display(self):

        print("Queue:", self.queue)


# Create circular queue
cq = CircularQueue(3)

# Insert elements
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)

cq.display()

# Remove one element
cq.dequeue()

# Insert another element
cq.enqueue(40)

cq.display()
