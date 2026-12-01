class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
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
                  current.left= new_node
                  return
              current = current.left
          elif data > current.data:
              if current.right is None:
                  current.right = new_node
                  return
              current = current.right
          else:
              print("data is invalid")
              return
    #searching in a tree
    def search(self,key):
        current = self.root
        while current is not None:
            if key == current.data:
                return True
            elif key < current.data:
                current = current.left
            else: 
                current = current.right
        return False
    #inorder traversal
    def inorder(self,node):
        if node is None:
            return
        self.inorder(node.left)
        print(node.data,end=" ")
        self.inorder(node.right)
    #preorder transversal
    def preorder(self,node):
        if node is None:
            return
        print(node.data,end = " ")
        self.preorder(node.left)
        self.preorder(node.right)
    #postorder transversal
    def postorder(self,node):
        if node is None:
            return
        self.postorder(node.left)
        self.postorder(node.right)
        print(node.data,end=" ")
    #find minimum
    def dind_min(self):
        if self.root is None:
            return None
        current = self.root
        if current.left is not None:
            current = current.left
        return current.data
    def find_max(self):
        if self.root is None:
            return None
        current=self.root
        if current.right is not None:
            current=current.right
        return current.data
    def count_nodes(self,root):
        if root is None:
            return 0
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)
    def count_leaf_nodes(self,node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return (self.count_leaf_nodes(node.left) + self.count_leaf_nodes(node.right) )

    #counting non leaf nodes
    def non_count_node(self,node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 0
        return (1 +self.self.non_count_node(node.left) + self.self.non_count_node(node.right))
    #height of the tree
    def height(self,node):
            if node is None:
                return
            left_height = self.height(node.left)
            right_height = self.height(node.right)
            return (1 + max(left_height,right_height))
tree=BST()
tree.insert(10)
tree.insert(28)
tree.insert(98)
tree.insert(68)
print(tree.search(60))
print(tree.search(25))
        

        


