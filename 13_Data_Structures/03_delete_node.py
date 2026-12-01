
# Delete a Node from Linked List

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

# Value to delete
value = 30

# Check if head needs to be deleted
if head is not None and head.data == value:
    head = head.next

else:
    current = head

    while current is not None and current.next is not None:

        if current.next.data == value:
            current.next = current.next.next
            break

        current = current.next

# Display linked list
current = head

while current is not None:
    print(current.data, end=" -> ")
    current = current.next

print("None")
