# a = int(input("Enter any no "))

# if a%2 == 0:
#     print("Even no. ")
# else:
#     print("odd no.")


grade = int(input("Enter Your grade "))

if grade >= 90:
    print("Excellent")
elif grade >=75:
    print('good')
elif grade >=50:
    print('average')
else:
    print('fail')

age = int(input("Enter your age "))
membership = input("Do you have membership yes or no ")
invitation = input("Do you have invitaton yes or no ")

if age >= 18:
    if membership == "yes":
        if invitation == "yes":
            print('you can enter')
        else:
            print('you are not allowed')
else:
    print("you are not allowed")

if age >= 18 and membership == "yes" and invitation == "yes":
    print("you can enter")
else:
    print("you are not allowed")



day = "Tuesday"
message = ""

match day:
    case "Monday":
        message = "Start of the week!"
    case "Tuesday":
        message = "Second day."
    case "Wednesday":
        message = "Hump day."
    case _:
        message = "Some other day."

print(message)
# Output: Second day.

'''grade = int(input("Enter Your grade ")) this is wrong approach

match grade:
    case grade >= 95:
        print('A grade')
    case grade >= 75:
        print('B grade')
    case grade >= 55:
        print('C grade')
    case _:
        print('Fail')

Rule to remember

If there is > < >= <= and or → use if-elif 

If you are checking “equals to” → use match-case
'''


