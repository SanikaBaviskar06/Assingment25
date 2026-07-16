#what are instance variable and class variable?

class Demo:
    value1 = 10  #class variable
    value2 = 20

    def __init__(self):
        self.No1 = 11
        self.No2 = 21

    def Display(self):
        print("Instsance variable :")
        print(self.No1)
        print(self.No2)

        print("class variable :")
        print(Demo.value1)
        print(Demo.value2)

obj1 =Demo()
obj2 =Demo()

obj1.Display()
obj2.Display()