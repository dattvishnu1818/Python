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
#         print("{} is prime{} num".format(num))

# n =['h', 'e', 'l', 'l', 'o']
# print(n)
# for i in n:
#     print(type(i))
#     if i=='l':
#         n[2]='j'
# print(n)

# lst = list(s)
# # modify
# s = "".join(lst)

for i in range(1,21):
    if i%3 == 0 and i%5 == 0:
        print("FizzBuzz")
    elif i%3 == 0:
        print("fizz")
    elif i%5 == 0:
        print("Buzz")



# i = 100
# while i> 99:
#     a = int(input('Enter any num '))
#     if a < 0:
#         break

# f = int(input("Enter any no. "))
# fact = 1
# for i in range(1,f+1):
#     fact = fact*i
# print(f'{f} factorial is {fact}')

# for i in range(6):
#     for j in range(6-i):
#         print(' ' ,end=" ")
#     for k in range(2*i-1):
#         print('*',end=" ")
#     print()





# for i in range(6):
#     for j in range(i):
#         print(i,end=" ")
#     print()

# for i in range(7):
#     for j in range(7):
#         if i == 3 or j == 3:
#             print("*",end=" ")
#         else:
#             print(' ',end=" ")
#     print()

# rows = int(input("Enter the row size for the pattern: "))
# for i in range(1, rows + 1):  # Outer loop for rows
#     for j in range(1, rows  + 1):  # Inner loop for columns
#         if i == rows  // 2 + 1 or j == rows  // 2 + 1:  # Print stars in plus pattern
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")  # Print space
#     print()

# for i in range(8):
#     for j in range(8):
#         if i == j or i+j == 7:
#             print(i,j,end=" ")
#         else:
#             print(' ',end=" ")
#     print()

# for i in range(8):
#     for j in range(8):
#         print(i,j,end="     ")
#     print()
#     print()

# for i in range(6):
#     for j in range(6-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         print('*',end=" ")
#     print()

# for i in range(8):
#     print("i =", i)
#     for j in range(8):
#         print("   j =", j)

# for i in range(6):
#     for j in range(6):
#         if i == 0 and j==0 or i == 5 and j ==5 or i == 5 and j == 0 or i == 0 and j == 5 :
#             print(' ',end=" ")
#         else:
#             print("*",end=" ")
#     print()


# i = 10
# while i > 0:
#     print(i)
#     i = i-1

# for i in range(1,6):
#     for j in range(1,i+1):
#         if j == 1 or j == i: 
#             print('*',end=" ")
#         else:
#             print(" ",end=" ")
#     for k in range((6-i)*2):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         if j == 1 or j == i: 
#             print('*',end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# for i in range(6,0,-1):
#     for j in range(1,i+1):
#         print('*',end=" ")
#     for k in range((6-i)*2):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         print('*',end=" ")
#     print()


# for i in range(1,6):
#     for j in range(1,i+1):
#         print('*',end=" ")
#     for k in range((6-i)*2):
#         print(' ',end= " ")
#     for j in range(1,i+1):
#         print('*',end=" ")
#     print()
# for i in range(6,0,-1):
#     for j in range(1,i+1):
#         print('*',end=" ")
#     for k in range((6-i)*2):
#         print(' ',end= " ")
#     for j in range(1,i+1):
#         print('*',end=" ")
#     print()

# for i in range(6):
#     for j in range(6):
#         if i == 0 or i ==5 or j == 0 or j == 5: 
#             print("*",end=" ")
#         else:
#             print(' ',end=" ")
#     print()
        
        

# for i in range(1,6):
#     for j in range(1,i+1):
#         if i == 1 or j == 1 or i ==j:
#             print('*',end=" ")
#         else:
#             print(' ',end= " ")
#     for k in range((6-i)*2):
#         print(' ',end= " ")
#     for j in range(1,i+1):
#         print('*',end=" ")
#     print()
# for i in range(6,0,-1):
#     for j in range(1,i+1):
#         print('*',end=" ")
#     for k in range((6-i)*2):
#         print(' ',end= " ")
#     for j in range(1,i+1):
#         print('*',end=" ")
#     print()

# for i in range(6):
#     for j in range(6):
#         print(i,j , end="   ")
#     print()

# for i in range(6):
#     for j in range(6-i):
#         print(" ",end=" ")
#     for k in range(i):
#         print('*',end=" ")
#     print()

# cha = 'count the each letter'
# count = {}
# for i in cha:
#     if i 