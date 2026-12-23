from functools import total_ordering


product = "Wireless mouse"   # str
quantity = 2                 # int
unit_price = 499.0           # float, rupees
discount_percent = 10        # int
is_payment_failed = False    # bool

Subtotal = quantity * unit_price
print ("Subtotal = " , Subtotal)

Discount_amount = Subtotal * discount_percent / 100 
print("Discount_amount = ", Discount_amount)
taxable = Subtotal - Discount_amount 
print("Taxable = ", taxable)
GST = taxable * 0.18
print("GST = " , GST)
Total = taxable + GST
print(Total)


print(f"Product : {product}")
print(f"Quantity : {quantity}")
print(f"Unit Price: {499:.2f}")
print(f"Subtotal: {Subtotal:.2f}")
print(f"Discount Amount : {Discount_amount:.2f}")
print(f"Taxable Amount {taxable:.2f}")
print("GST = 18%")
print(f"Total Price of Product is {Total:.2f}")