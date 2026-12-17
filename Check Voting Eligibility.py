def voting_eligibility(age):
    if age>=18:
        return("Eligible for vote")
    return("Not Eligible for vote")
age=int(input("Enter the age for validation: "))
voting_eligibility(age)
print(voting_eligibility(age))