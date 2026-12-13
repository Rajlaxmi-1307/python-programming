# Preorder Traversal of Binary Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Preorder traversal function
def preorder(root):

    if root is not None:

        # Visit root node
        print(root.data, end=" ")

        # Visit left subtree
        preorder(root.left)

        # Visit right subtree
        preorder(root.right)


# Create Binary Tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

# Display traversal
print("Preorder Traversal:")
preorder(root)
