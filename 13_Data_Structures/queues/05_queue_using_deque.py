# Queue implementation using deque

from collections import deque

# Create an empty queue
queue = deque()

# Insert elements
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)

# Remove front element
removed = queue.popleft()

print("Removed element:", removed)
print("Updated Queue:", queue)
