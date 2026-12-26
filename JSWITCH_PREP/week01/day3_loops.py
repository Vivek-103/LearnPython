
product = "Wireless mouse"
unit_price = 499.0
discount_percent = 10

print(f"Product: {product}")
print(f"Unit price: Rs {unit_price:.2f}")

for quantity in [1, 2, 5]:

    subtotal = quantity * unit_price
    discount = subtotal * discount_percent / 100
    taxable = subtotal - discount
    gst = taxable * 18 / 100
    total = taxable + gst

    print(f"\n--- Quantity: {quantity} ---")
    print(f"Subtotal: Rs {subtotal:.2f}")
    print(f"Discount: Rs {discount:.2f}")
    print(f"Taxable Amount: Rs {taxable:.2f}")
    print(f"GST (18%): Rs {gst:.2f}")
    print(f"Final Total: Rs {total:.2f}")

    if total < 500:
        print("Warning: Below minimum order value")
