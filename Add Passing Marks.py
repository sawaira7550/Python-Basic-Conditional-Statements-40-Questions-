# Check whether the marks are below 35.
# Add 5 marks only when the condition is true.
# Return the updated marks.

def add_passing_marks(marks):
    # Write your code here
    if (marks<35):
        marks+=5
        return marks
    return marks
marks=(eval(input("Enter your marks: ")))
print(f"Updated Marks {add_passing_marks(marks)}")