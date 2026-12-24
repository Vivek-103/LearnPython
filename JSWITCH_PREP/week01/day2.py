

product = "Wireless mouse"   # str
quantity = 1                # int
unit_price = 499.0           # float, rupees
discount_percent = 10        # int
is_payment_failed = True    # bool

Subtotal = quantity * unit_price
Discount_amount = Subtotal * discount_percent / 100 
taxable = Subtotal - Discount_amount 
GST = taxable * 0.18
Total = taxable + GST

if is_payment_failed == False:
    print("Order Failed")
elif Total <100:
    print("Minimum valued needed")
elif quantity >= 100:
    print("BULK ORDER , EXTRA REVIEWS NEEDED")
else:
    print(f" Order Succeded \n Product : {product} \n Quantity : {quantity} \n Unit Price: {499:.2f} \n Subtotal: {Subtotal:.2f} \n Discount Amount : {Discount_amount:.2f} \n Taxable Amount {taxable:.2f} \n GST = 18% \n Total Price of Product is {Total:.2f}")
    

