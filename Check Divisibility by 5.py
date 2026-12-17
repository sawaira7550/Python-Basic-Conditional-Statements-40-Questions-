def check_divisibility_by_5(n):
    # Write your code here
    if n %5==0:
        return("Number is divisible by 5 ")
    return("No, The number is not divisible by 5")
n=eval(input("Enter the number for checking divisibility by 5: "))
print(f"Result: {check_divisibility_by_5(n)}")