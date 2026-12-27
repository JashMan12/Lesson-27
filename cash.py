class computer:
    def __init__(self):
        self.__maxprice=(900)
    def sell(self):
        print("Selling price is", self.__maxprice)
    def setprice(self,price):
        self.__maxprice=price
C=computer()
C.sell()
C.__maxprice=(1000)
C.sell()
C.setprice(1000)
C.sell()