# for i in range(10,0,-1):
#     print(i)

# for i in range(1,20):
#     if i%2==0:
#         print(i)

# var = 'hello'

# for i in var:
#     print(i)

# for i in range(1,21):
#     if i == 7:
#         break
#     print(i)

# for i in range(3):
#     for j in range(3):
#         print("*" , end=" ")
#     print()

# for i in range(3):
#     print('*')

# rows = 5
# for i in range(5, 0,-1):
#     # Print leading spaces
#     print(' ' * (5 - i), end='')
#     # Print stars
#     print('*' * (2 * i - 1))

# for i in range(5, 0, -1):
#     # print spaces
#     for space in range(5 - i):
#         print(" ", end="")
    
#     # print stars
#     for star in range(2 * i - 1):
#         print("*", end="")
    
#     print()

for i in range(5):
    for j in range(i):
        print('*',end=" ")
    print()
for i in range(5,0,-1):
    for j in range(i):
        print('*',end=" ")
    print()    
