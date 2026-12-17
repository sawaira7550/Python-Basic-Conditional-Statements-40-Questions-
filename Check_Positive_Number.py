# Check whether n is greater than zero.
# Use an if statement without else or elif.
# Return "Positive" or an empty string.

def check_positive(n):
    # Write your code here
    if(n>0):
        return("Number is Positive")
    return("")
n=eval(input("Enter the Number: "))
result=check_positive(n)
print(result)
