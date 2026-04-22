class MyMeta(type):
    def __new__(cls, name, bases, dct):
        print("Class is being created")
        return super().__new__(cls, name, bases, dct)

class Test(metaclass=MyMeta):
    pass

t = Test()