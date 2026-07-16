#explain instance method , class methods , and methods

class Demo:
    value1 = 10   #class variable
    value2 = 20

    def __init__(self, y):
        self.No1 = 11
        self.No2 = 20
     
     #instance method
    def fun(self):
        print("Inside Instance method")
        print(self.No1)
        print(self.No2)
        print(Demo.value1)
        print(Demo.value2)


    #classmethod
    @classmethod
    def gun(cls):
        print("Inside class method")
        print(cls.value1)
        print(cls.value2)

    #static method
    @staticmethod
    def sun():
        print("Inside static method")
        print(Demo.value1)
        print(Demo.value2)

obj = Demo(20)
obj.fun()
Demo.gun()
Demo.sun()