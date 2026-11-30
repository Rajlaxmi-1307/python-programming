# Create a Singly Linked List

# Step 1: Create Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Step 2: Create nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)

# Step 3: Connect nodes
node1.next = node2
node2.next = node3
node3.next = node4

# Step 4: Set head
head = node1

# Step 5: Display linked list
current = head

while current is not None:
    print(current.data, end=" -> ")
    current = current.next

print("None")
