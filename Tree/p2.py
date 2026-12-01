from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert a value
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left

            elif data > current.data:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

            else:
                print("Duplicate value not allowed")
                return

    # Search a value
    def search(self, data):
        current = self.root

        while current is not None:
            if data == current.data:
                return True

            elif data < current.data:
                current = current.left

            else:
                current = current.right

        return False

    # Inorder: Left - Root - Right
    def inorder(self, node):
        if node is None:
            return

        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)

    # Preorder: Root - Left - Right
    def preorder(self, node):
        if node is None:
            return

        print(node.data, end=" ")
        self.preorder(node.left)
        self.preorder(node.right)

    # Postorder: Left - Right - Root
    def postorder(self, node):
        if node is None:
            return

        self.postorder(node.left)
        self.postorder(node.right)
        print(node.data, end=" ")

    # Level order traversal
    def level_order(self):
        if self.root is None:
            return

        queue = deque([self.root])

        while queue:
            current = queue.popleft()
            print(current.data, end=" ")

            if current.left is not None:
                queue.append(current.left)

            if current.right is not None:
                queue.append(current.right)

    # Find minimum
    def find_min(self):
        if self.root is None:
            return None

        current = self.root

        while current.left is not None:
            current = current.left

        return current.data

    # Find maximum
    def find_max(self):
        if self.root is None:
            return None

        current = self.root

        while current.right is not None:
            current = current.right

        return current.data

    # Count total nodes
    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    # Count leaf nodes
    def count_leaf_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaf_nodes(node.left)
            + self.count_leaf_nodes(node.right)
        )

    # Count non-leaf nodes
    def count_non_leaf_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 0

        return (
            1
            + self.count_non_leaf_nodes(node.left)
            + self.count_non_leaf_nodes(node.right)
        )

    # Find height
    def height(self, node):
        if node is None:
            return 0

        left_height = self.height(node.left)
        right_height = self.height(node.right)

        return 1 + max(left_height, right_height)
    #search
    def search(self,key):
        current = self.root
        if key < current.data:
            
    

# Create the BST
tree = BST()

# Insert values
values = [50, 30, 70, 20, 40, 60, 80]

for value in values:
    tree.insert(value)


# Perform operations
print("Inorder:")
tree.inorder(tree.root)

print("\nPreorder:")
tree.preorder(tree.root)

print("\nPostorder:")
tree.postorder(tree.root)

print("\nLevel Order:")
tree.level_order()

print("\nMinimum:", tree.find_min())
print("Maximum:", tree.find_max())

print("Total Nodes:", tree.count_nodes(tree.root))
print("Leaf Nodes:", tree.count_leaf_nodes(tree.root))
print("Non-Leaf Nodes:", tree.count_non_leaf_nodes(tree.root))

print("Height:", tree.height(tree.root))

print("Search 40:", tree.search(40))
print("Search 100:", tree.search(100))