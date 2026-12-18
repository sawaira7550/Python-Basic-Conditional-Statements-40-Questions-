#Given two numbers, replace the first number with the 
# second if the second is greater. 
# Return the updated first number.
def update_maximum_value(a,b):
    if b>a:
        a=b
        return (a)
    return (a)

a=int(input("Enter the First Number: "))
b=int(input("Enter the Second Number: "))
print(f"Updated Number: {update_maximum_value(a,b)}")