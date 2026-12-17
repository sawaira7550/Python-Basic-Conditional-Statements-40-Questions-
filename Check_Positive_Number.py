# Check whether n is greater than zero.
# Use an if statement without else or elif.
# Return "Positive" or an empty string.

def check_positive(n):
    # Write your code here
    if(n>0):
        print("Number is Positive")
    else:
        print("Number is not Positive")
n=eval(input("Enter the Number: "))
check_positive(n)
