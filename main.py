print("Enter Marks Obtained in 4 Subjects:")
marks1 = int(input())
marks2 = int(input())
marks3 = int(input())
marks4 = int(input())

tot = marks1 + marks2 + marks3 + marks4
avg = int(tot / 5)

validRange = range(0, 101)

if avg not in validRange:
    print("Invalid Input")
elif avg in range(91, 101):
    print("Your Grade is A1")
elif avg in range(81, 91):
    print("Your Grade is A2")
elif avg in range(71, 81):
    print("Your Grade is B1")
elif avg in range(61, 71):
    print("Your Grade is B2")
elif avg in range(51, 61):
    print("Your Grade is C1")
elif avg in range(41, 51):
    print("Your Grade is C2")
elif avg in range(33, 41):
    print("Your Grade is D")
elif avg in range(21, 33):
    print("Your Grade is E1")
elif avg in range(0, 21):
    print("Your Grade is E2")