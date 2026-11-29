class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def show(self):
        print("Name:",self.name)
        print("age:",self.age)
s=student("Rahul",24)

s.show()