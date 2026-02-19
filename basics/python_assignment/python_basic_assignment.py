# a = int(input('Enter first no. '))
# b = int(input('Enter second no. '))

# print("Addition:", a + b)
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", a / b)
# print("Modulus:", a % b)
# print("Floor Division:", a // b)
# print("Exponentiation:", a ** b)

# que 2
# x = 10
# y = 20.5
# sum = x+y
# print(sum)
# print(type(sum))

# que 3
# num = input('Enter any no. ')

# num_int = int(num)
# num_float = float(num)

# print(num_int+num_float)
# print(num_int*num_float)

# que 4
# p = input('Enter the int value ')
# q = input('Enter the float value ')
# r = input('Enter the boolean value ')

# p_int = int(p)
# q_float = float(q)
# r_boolean = bool(r)

# print(type(p_int))
# print(type(q_float))
# print(type(r_boolean))

# que 5
# eng = int(input("Enter Eng marks "))
# math = int(input("Enter Math marks "))
# science = int(input("Enter Science marks "))

# avg = eng+math+science/3
# print(float(avg)) 

# Question 6: Take a user input and try to convert it into an integer.
# If conversion fails, print a message like "Invalid input, please enter a number."

user_input = input("Enter any no. ")


if user_input.isdigit():
    num = int(user_input)
    print(num)

else:
    print("Invalid input, please enter a number.")