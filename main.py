# AI Python Starter Project
# Author: Kamran (Student)

class Mobile:
    def __init__(self, brand="", model="", color="", price=0):
        self.brand = brand
        self.model = model
        self.color = color
        self.price = price

    def display(self):
        print("\n===== MOBILE DETAILS =====")
        print("Brand :", self.brand)
        print("Model :", self.model)
        print("Color :", self.color)
        print("Price :", self.price)

    def apply_discount(self):
        if self.price > 20000:
            discount = self.price * 0.10
            self.price = self.price - discount
            print("\nDiscount Applied: 10%")
            print("New Price:", self.price)
        else:
            print("\nNo Discount Available")

    
    def get_mobile_input(self):
        print("\nEnter Mobile Details:")
        self.brand = input("Brand: ")
        self.model = input("Model: ")
        self.color = input("Color: ")
        self.price = int(input("Price: "))


# MAIN PROGRAM

mobile1 = Mobile()
mobile1.get_mobile_input()
mobile1.display()
mobile1.apply_discount()