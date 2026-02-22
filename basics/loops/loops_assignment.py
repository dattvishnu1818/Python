# for i in range(6):
#     for j in range(i):
#         print('*', end=" ")
#     print()


# num = int(input('Enter the num to check prime or not '))

# for i in range(2,num):
#     if num%i == 0:
#         print(f"{num} is not prime num")
#         break
#     else:
#         print(f"{num} is prime num")

# for i in range(1,21):
#     if i%3 == 0:
#         print("fizz")
#     elif i%5 == 0:
#         print("Buzz")
#     elif i%3 == 0 and i%5 == 0:
#         print("FizzBuzz")



# i = 100
# while i> 99:
#     a = int(input('Enter any num '))
#     if a < 0:
#         break

f = int(input("Enter any no. "))
fact = 1
for i in range(1,f+1):
    fact = fact*i
print(f'{f} factorial is {fact}')

