# Function to calculate discounted price
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount, True  # Returning final price AND discount status
    else:
        return price, False

# Get user input (outside the function)
original_price = float(input("Enter the original price: "))
discount_percentage = float(input("Enter the discount percentage: "))

# Calculate final price
final_price, discount_applied = calculate_discount(original_price, discount_percentage)

# Display result
if discount_applied:
    print(f"Discount applied! The final price is: {final_price:.2f}")
else:
    print(f"No discount applied. The price remains: {final_price:.2f}")
