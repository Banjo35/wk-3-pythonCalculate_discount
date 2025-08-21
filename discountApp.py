def calculate_discount(price, discount_percent):

   if discount_percent >= 20:
        Total_price = (price * discount_percent / 100)
        return Total_price

   else:
       return price



price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the Discount Percent: "))


Total_price = calculate_discount(price, discount_percent)
print("The Total Price Is:", "Total_price")
