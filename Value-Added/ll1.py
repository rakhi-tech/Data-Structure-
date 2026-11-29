class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def insert(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node
    def insert_begining(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    
        
    def display(self):
        temp=self.head
        while temp:
            print("linkedlist",temp.data)
            temp=temp.next
        print("none")
ll=linkedlist()
ll.insert(5)
ll.insert(15)
ll.insert(25)
ll.insert(35)
ll.display()
ll.insert_begining(10)
ll.display()