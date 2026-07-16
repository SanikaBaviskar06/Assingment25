#what is a destructor? when is __del__() called?

class Demo:
    def __init__(self):
        print("constructor called")

    def __del__(self):
        print("Desturctor called")

obj = Demo()

del obj