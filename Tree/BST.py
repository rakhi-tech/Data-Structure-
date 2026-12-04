class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
class BST:
    def __init__(self):
        self.root = None
    def insert(self,data):
        new_node = Node(data)
        if self.root is None:
            self.root=new_node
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
                current = current.right
            else:
                print("data is invalid")
                return
    def assending(self,node):
        if node is None:
            return
        self.assending(node.left)
        print(node.data,end=" ")
        self.assending(node.right)
    def min(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current=current.left
        return current.data
    def max(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.data
    def count_50(self,node):
        if node is None:
            return 0
        c = 0
        if node.data > 50:
            c=1
        return (c+self.count_50(node.left)+self.count_50(node.right))
    def search(self,key):
        
        current = self.root
        while current.data is not None:
            if key == current.data:
                return True
            elif key < current.data:
                current = current.left
            else:
                current = current.right
            return False
    
    def total(self,node):
        if node is None:
            return 0
        
        return node.data+self.total(node.left),self.total(node.right)
b=BST()
values = [45,78,32,89,56,92,67,34,85,73,61,98]
for value in values:
    b.insert(value)
print("score in assending order:")
b.assending(b.root)
print("lowest score:",b.min)
print("highest score:",b.max)
print("score above 50:",b.count_50(b.root))
data =int(input("enter the number:"))
if b.search(data):
    print("data is found:")
else:
    print("data is not foundt")


