class Node:
    def __init__(self,p_id,p_name,qty,price):
        self.p_id=p_id
        self.p_name=p_name
        self.qty=qty
        self.price=price
        self.next=None
class SSL:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
    #search
    def search(self,key):
        temp=self.head
        while temp:
            if temp.p_id == key:
                print("product is found:",temp.p_name)
                return
            temp=temp.next
        print("product not found")
    #update
    def update(self,key,new_qty):
        temp=self.head
        while temp:
            if temp.p_id == key:
                temp.qty=new_qty
                print("product is updated")
                return
            temp=temp.next
        print("product not found")