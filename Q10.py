#why do we use @classmethod and @staticmethod decorator?

class Demo:
    x = 100

    @classmethod
    def showclass(cls):
        print("class variable :", cls.x)

    @staticmethod
    def show():
        print("static method")

Demo.showclass()
Demo.show()