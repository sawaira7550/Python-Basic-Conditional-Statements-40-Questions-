def shopping_discount(total_bill):
    if total_bill>1000:
        discount=total_bill*0.1
        discounted_bill=total_bill-discount
        return (f"Congratualtions! You get 10% OFF.\nYour new bill is {discounted_bill}")
    return (f"We are Sorry you are not eligible for Discount.\n Your current bill is {total_bill}")
total_bill=eval(input("Enter Your Bill please! "))
result=shopping_discount(total_bill)
print(result)