def calculate_cart(price, quantity):
    return price * quantity

# Automated Test
assert calculate_cart(500, 2) == 1000, "Test Failed!"
print("SUCCESS: All online shopping cart tests passed!")
