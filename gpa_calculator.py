print("===================================")
print(      "GPA CALCULATOR "            )
print("===================================")
sub=int(input("\nEnter Number Of Subjects:"))
print("\n-----------------------------------")
weighted_pts=0
total_credits=0
for i in range(1,sub+1):
    print(f"\nSubject {i}")
    subnam=input("Enter Subject Name:")
    gp=int(input("Enter the grade point:"))
    credit=int(input("Enter the credit :"))
    weighted_pts+=gp*credit
    total_credits+=credit
GPA= weighted_pts/total_credits
print("--------------------------------------")
print("RESULT SUMMARY")
print("---------------------------------------")
print("Total Weighted points:",weighted_pts)
print("Total Credits:",total_credits)
print("\n====================================")
print("Final GPA:",GPA)
print("====================================")
