# Check whether the number is negative.
# Change its sign only if needed, without abs().
# Return the resulting number.

def convert_negative_to_positive(n):
    # Write your code here
    if (n<0):
        n=-1*n
        return (n)
    return (n)
print("Result: ",convert_negative_to_positive(eval(input("Enter the number for converting negative to positive: "))))