# Check whether n is less than zero.
# Use only an if statement.
# Return "Negative" or an empty string.

def check_negative(n):
    # Write your code here
    if (n<0):
        return "Negative"
    return ""
n=int(input("Enter: "))
result=check_negative(n)
print(result)