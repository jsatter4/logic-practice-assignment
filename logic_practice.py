# Samantha Satterfield
# 3/24/2026

print("-=-=-=-=-=-=-=-=<VOTE CHECKER")
inputAge = int(input("User's Age: "))
if inputAge < 18:
    print("User is not eligible to vote.")
else:
    print("User is eligible to vote.")

print("-=-=-=-=-=-=-=-=<NUMBER COMPARER")
inputComp1 = float(input("First Number to Compare: "))
inputComp2 = float(input("Second Number to Compare: "))
print(f"{inputComp1} < {inputComp2} ? ---> {inputComp1 < inputComp2}")
print(f"{inputComp1} > {inputComp2} ? ---> {inputComp1 > inputComp2}")
print(f"{inputComp1} >= {inputComp2} ? ---> {inputComp1 >= inputComp2}")
print(f"{inputComp1} <= {inputComp2} ? ---> {inputComp1 <= inputComp2}")
print(f"{inputComp1} == {inputComp2} ? ---> {inputComp1 == inputComp2}")
print(f"{inputComp1} != {inputComp2} ? ---> {inputComp1 != inputComp2}")

print("-=-=-=-=-=-=-=-=<PASSED CLASS CHECKER")
inputScore = float(input("Score: "))
inputAttend = float(input("Attendance Percentage: "))
if inputScore >= 70 and inputAttend >= 80:
    print("Course passed!")
else:
    print("Course failed.")

print("-=-=-=-=-=-=-=-=<LIBRARY ACCESS CHECKER")
inputStudentID = input("Do you have a student ID? (y/n): ").lower
inputLibCard = input("Do you have a library card? (y/n): ").lower
if inputStudentID == "y" or inputLibCard == "y":
    print("You can go to the library.")
else:
    print("No library for u.")

print("-=-=-=-=-=-=-=-=<BANNED CHECKER")
inputBanned = input("Are you banned? (y/n): ").lower()
if not inputBanned == "y":
    print("Access Granted.")
else:
    print("Access Denied.")

print("-=-=-=-=-=-=-=-=<SCHOLARSHIP CHECKER")
inputGPA = float(input("GPA: "))
inputVolenteerHours = int(input("Number of volunteer hours: "))
inputLeadershipRole = input("Did you perform a leadership role? (y/n): ")
if inputGPA >= 3.5 and (inputVolenteerHours >= 50 or inputLeadershipRole == "y"):
    print("You qualify for a scholarship!")
else:
    print("no higher education for u. >:(")


