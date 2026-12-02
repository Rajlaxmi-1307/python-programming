# Reverse a Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)

# Connect nodes
node1.next = node2
node2.next = node3
node3.next = node4

head = node1

# Reverse linked list
previous = None
current = head

while current is not None:

    next_node = current.next

    current.next = previous

    previous = current
    current = next_node

head = previous

# Display reversed list
current = head

while current is not None:
    print(current.data, end=" -> ")
    current = current.next

print("None")
