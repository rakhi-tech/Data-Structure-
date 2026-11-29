class student:
    def __init__(self,name):
        self.name=name
        print("constructor is created")
    def show(self):
        print(self.name)
    def __del__(self):
        print("object is destroyed!")
s=student("Rahul")
s.show()
del s