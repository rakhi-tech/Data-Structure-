class Node :
    def __init__(self,data):
        self.t_Id = data
        self.next = None
class Stack:
    def __init__(self):
        self.top = None
    def isempty(self):
        return self.top is None
    def push(self,new_node):
        new_node.next = self.top
        self.top = new_node
    def display(self):
        temp=self.top
        print("ticket id")
        while temp:
            print(temp.t_Id)
            temp=temp.next
    def pop(self):
        if self.isempty():
            print("stack is empty")
            return None
        else:
            temp=self.top
            cancel = temp.t_Id
            self.top = self.top.next
            temp = None
            return cancel
    def canceled(self):
        ticket= self.pop()
        if self.pop is not None:
            print("cancel tickets",ticket)
    def search(self,key):
        temp=self.top
        while temp:
            if temp.t_Id == key:
                print("Id found",key)
                return
            temp=temp.next
        print("not found")
    def count(self):
        temp=self.top
        c =0
        while temp:
            c+=1
            temp=temp.next
        print("total no of rservations",c)

s=Stack()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.push(Node(40))
s.push(Node(50))
s.push(Node(60))
s.push(Node(70))
s.display()
s.pop()
s.canceled()
s.search(10)
s.count()



    

