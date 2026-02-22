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

# for i in range(5):
#     for j in range(i):
#         print('*',end=" ")
#     print()
# for i in range(5,0,-1):
#     for j in range(i):
#         print('*',end=" ")
#     print()

# i = 1

# while i <= 10:
#     print(i)
#     i = i + 1

request_data = {
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "age": 25
}

# for key, value in request_data.items():
#     print(key, ":", value)

# for key in request_data.keys():
#     print(key)

# for value in request_data.values():
#     print(value)

# cart = [
#     {"item": "Laptop", "price": 50000},
#     {"item": "Mouse", "price": 500}
# ]

# total = 0

# for product in cart:
#     total += product["price"]

# print("Total bill:", total)

# cart_2 = [
#     {"item": "Laptop", "price": 50000},
#     {"item": "Mouse", "price": 500}
# ]

# for product in cart_2:
#     for key , value in product.items():
#         print(key , value)

# cart_3 = [
#     {"item": "Laptop", "price": 50000},
#     {"item": "Mouse", "price": 500}
# ]
# for product in cart_3:
#     print(product['item'])
# for product in cart_3:
#     print(product['item'], product['price'])

# list = ['apple', 'banana', 'orange']

# for i in list:
#     print(i)

# for i in range(1,6):
#     print(i)


# for i in "python":
#     print(i)

# for i in range(0,10):
#     if i%2 != 0:
#         continue
#     print(i)

# for i in range(0,5):
#     if i == 3:
#         break
#     print(i)

# i = 10
# while i >= 1:
#     print(i)
#     i = i - 1

# sum = 0

# for i in range(101):
#     sum = sum + i
# print(sum)

# marks = [10,20,30,40,50,60,70,80]

# for i in marks:
#     if i >= 50:
#         print("Pass")
#     else:
#         print('fail')

# string = 'hello world'

# for i in string:
#     if i in ['a', 'e', 'i', 'o', 'u']:
#         print(i)

# str = 'banana and apple'
# count = 0 

# for i in str:
#     if i == "a":
#         count = count +1
# print(count)

# for i in range(6):
#     for j in range(i):
#         print('*',end=" ")
#     print()

# for i in range(6):
#     for j in range(6-i):
#         print(' ', end=" ")
#     for k in range(1,2*i):
#         print('*',end=' ')
#     print() 

# for i in range(6,0,-1):
#     for j in range(i):
#         print('*',end=" ")
#     print()


# for i in range(1,6):
#     for j in range(1,6):
#         if i == 1 or i == 5 or j == 1 or j == 5:
#             print(j, end=" ")
#         else:
#             print(' ',end=" ")
#     print()

for i in range(1,6):
    for j in range(1,i+1):
        if j == 1 or i == 5 or i == j:
            print('*' ,end=" ")
        else:
            print(' ' , end=" ")
    print()





