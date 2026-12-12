# Inorder Traversal of Binary Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Inorder traversal function
def inorder(root):

    if root is not None:

        # Visit left subtree
        inorder(root.left)

        # Visit root node
        print(root.data, end=" ")

        # Visit right subtree
        inorder(root.right)


# Create Binary Tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

# Display traversal
print("Inorder Traversal:")
inorder(root)
