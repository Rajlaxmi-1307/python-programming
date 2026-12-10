# Create a Binary Tree

# Step 1: Create Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Step 2: Create nodes
root = Node(10)
root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

# Step 3: Display root and child nodes
print("Root Node:", root.data)
print("Left Child:", root.left.data)
print("Right Child:", root.right.data)

print("Left Child of 20:", root.left.left.data)
print("Right Child of 20:", root.left.right.data)
