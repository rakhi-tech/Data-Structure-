#linear queue
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.front=self.rear=new_node
            return
        self.rear.next=new_node
        self.rear=new_node
    def dequeue(self):
        if self.rear is None:
            return "queue is empty"
        temp=self.front
        self.front=temp.next
        if self.front is None:
            self.rear = None
        return temp.data
        
    def print(self):
        temp=self.front
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print()
q=queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(60)
q.print()
q.dequeue()
q.dequeue()
q.print()
    