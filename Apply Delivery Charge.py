# Compare the order amount with 500.
# Add 50 only when the amount is below 500.
# Return the total order amount.

def apply_delivery_charge(amount):
    # Write your code here
    if (amount<500):
        amount +=50
        return amount
    return amount
amount=eval(input("Enter your Bill: "))
print(f"Your Bill is {apply_delivery_charge(amount)}")
