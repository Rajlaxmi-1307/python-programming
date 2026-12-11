# Insert Nodes into a Binary Search Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert function
def insert(root, value):

    # If tree is empty
    if root is None:
        return Node(value)

    # Insert into left subtree
    if value < root.data:
        root.left = insert(root.left, value)

    # Insert into right subtree
    elif value > root.data:
        root.right = insert(root.right, value)

    return root


# Inorder display function
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Create BST
root = None

root = insert(root, 50)
root = insert(root, 30)
root = insert(root, 70)
root = insert(root, 20)
root = insert(root, 40)

# Display BST
print("BST elements:")
inorder(root)
