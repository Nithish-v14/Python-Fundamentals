class Bank:
    
    def __init__(self):
        self.__balance = 10000   # Private variable

    def get_balance(self):
        return self.__balance

# Creating object
b1 = Bank()
# print(b1.__balance)  # This will raise an error because __balance is private
print("Balance:", b1.get_balance())