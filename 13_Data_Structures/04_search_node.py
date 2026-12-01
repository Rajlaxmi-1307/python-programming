# Search an Element in Linked List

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

# Element to search
search = 30

current = head
position = 1
found = False

while current is not None:

    if current.data == search:
        print("Element found at position:", position)
        found = True
        break

    current = current.next
    position += 1

if not found:
    print("Element not found")
