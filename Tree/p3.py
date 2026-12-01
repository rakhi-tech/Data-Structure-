class Node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None
class BST:
    def __init__(self):
        self.root = None
    def insert(self,data):
        new_node=Node(data)
        if self.root is None:
            self.root = new_node
            return
        current = self.root
        while True:
            if data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current=current.left
            elif data > current.data:
                if current.right is None:
                    current.right = new_node
                    return
                current=current.right
            else:
                print("data is in valid")
                return 
    def inorder(self,node):
        if node is None:
            return 
        self.inorder(node.left)
        print(node.data,end=" ")
        self.inorder(node.right)
    def preorder(self,node):
            if node is None:
                return 
            print(node.data,end=" ")
            self.preorder(node.left)
            self.postorder(node.right)
    def postorder(self,node):
        if node is None:
            return
        self.postorder(node.left)
        self.postorder(node.right)
        print(node.data,end=" ")
    def find_min(self,node):
        if node is None:
            return 0
        current = self.root
        while current.left is not None:
            current=current.left
        return current.left
    def find_max(self,node):
        if node is Node:
            return 0
        current = self.root
        while current.right is not None:
            current= current.right
            return
        current=current.right
    def count_total_node(self,node):
        if node is None:
            return 0
        return (1+self.count_total_node(node.left)+self.count_total_node(node.right))
    def count_leaf_node(self,node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return (self.count_leaf_node(node.left)+self.count_leaf_node(node.right))
    def count_non_leaf_node(self,node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 0
        return (1+self.count_non_leaf_node(node.left)+self.count_non_leaf_node(node.right))
    def height(self,node):
        if node is None:
            return 0
        left_height = self.height(node.left)
        right_height=self.height(node.right)
        return(1 + max(left_height,right_height))
    def search(self,key):
        current = self.root
        while current is not None:
            if key == current.data:
                return True
            elif key < current.data:
                current=current.left
            else:
                current=current.right
        return False

b=BST()
values=[10,20,30,40,50,60,70]
for value in values:
    b.insert(value)
b.search(30)
b.search(40)
print("inorder")
b.inorder(b.root)
print("\npreorder")
b.preorder(b.root)
print("\\npostorder")
b.postorder(b.root)

print("min",b.find_min)
print("max",b.find_max)
print("Total Nodes:", b.count_total_node(b.root))
print("Leaf Nodes:", b.count_leaf_node(b.root))
print("Non-Leaf Nodes:", b.count_non_leaf_node(b.root))

print("Height:", b.height(b.root))

print("Search 40:", b.search(40))
print("Search 100:", b.search(100))
