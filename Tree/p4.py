class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,data):
        new_node=Node(data)
        if self.root is None:
            self.root=new_node
            return
        current=self.root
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
                print("invalid data")
                return
    def assending(self,node):
        if node is None:
            return
        self.assending(node.left)
        print(node.data,end=" ")
        self.assending(node.right)
    def highest(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.data
    def smallest(self):
        if self.root is None:
            return None
        current=self.root
        while current.left is not None:
            current=current.left
        return current.data
    def serach(self,key):
        current = self.root
        while current is not None:
            if key == current.data:
                return True
            elif key < current.data:
                current = current.left
            else:
                current = current.right
        return False
b=BST()
values=[45,78,32,89,56,92,67,34,85,73,61,98]
for value in values:
    b.insert(value)
print("Assending order")
b.assending(b.root)
print("highest score:",b.highest())
print("smallest score:",b.smallest())
print("search for 56:",b.serach(56))

            
        
                

