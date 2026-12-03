# Create a Doubly Linked List

class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None


# Create nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Connect nodes forward and backward
node1.next = node2
node2.prev = node1

node2.next = node3
node3.prev = node2

head = node1

# Display forward
print("Forward Direction:")

current = head

while current is not None:
    print(current.data, end=" <-> ")
    current = current.next

print("None")

# Display backward
print("Backward Direction:")

current = node3

while current is not None:
    print(current.data, end=" <-> ")
    current = current.prev

print("None")
