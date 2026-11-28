class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def push(self,data):
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node
    def pop(self):
        if self.isempty():
            print("stack is empty:")
        else:
            temp=self.top
            print(temp.data)
            self.top=self.top.next
            temp=None
    def reverse(self):
        temp=self.top
        while temp:
         st1.push(temp.data)
         temp=temp.next

    def print(self):
        temp=self.top
        while temp:
            print(temp.data)
            temp=temp.next
            
s=stack()
st1=stack()
s.push(29)
s.push(67)
s.push(88)
s.push(99)
s.print()
s.pop()
s.print()
s.reverse()
st1.print()