class student:
    def __init__(self):
        self.__age=0
    def get__age(self):
        return self.__age
    def set__age(self,age):
        if age > 0:
            self.__age=age
        else:
            print("invalid age")
s=student()
s.set__age(0)
print(s.get__age())