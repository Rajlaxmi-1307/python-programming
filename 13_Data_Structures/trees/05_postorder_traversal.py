# Postorder Traversal of Binary Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Postorder traversal function
def postorder(root):

    if root is not None:

        # Visit left subtree
        postorder(root.left)

        # Visit right subtree
        postorder(root.right)

        # Visit root node
        print(root.data, end=" ")


# Create Binary Tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

# Display traversal
print("Postorder Traversal:")
postorder(root)
