class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class SSL:
    def __init__(self):
        self.head = None
    def insert(self,new_node):
        if self.head is None:
            self.head = new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
    def display(self):
        temp=self.head
        if temp is None:
            print("SLL is empty")
            return
        else:
            while temp:
                print("Employee ID:",temp.data[0])
                print("Employee Name:",temp.data[1])
                print("Salary:",temp.data[2])
                temp=temp.next
    def search(self,key):
        temp =self.head
        while temp:
            if temp.data == key:
                print("data is found",key)
                return
            temp=temp.next
        print("data is not found")
        
