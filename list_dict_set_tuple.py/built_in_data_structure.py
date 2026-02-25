numbers = [10, 20, 30, 40]

print(numbers[0])     # 10 (indexing)
numbers.append(50)    # Add element
numbers.remove(20)    # Removes first occurrence
numbers.reverse()

print(numbers)



data = (10, 20, 30)
data2 = (40,50,60)

data3 = data + data2
print(data3)
print(data3.count(20))
print(data[1])  # 20

# data[1] = 300 #will give error