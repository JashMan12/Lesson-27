class Myclass:
    _privateVar=67
    def __init__(self):
        print("I am inside my class.")
    def __privatemeth(self):
        print("I am a private method")
    def hello(self):
        print("The value of priavte var is", Myclass._privateVar)
ob1=Myclass()
ob1.hello()     
ob1.__privatemeth()   