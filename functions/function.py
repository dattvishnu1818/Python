def area(len,width):
    area_cal = len*width
    return area_cal

# result = area(12,5)
# print(result)

# print(area(12,5))

a = [1,2,4,5,6]

# print(list(map(lambda x:x**2,a)))

# 2. Use a lambda function inside the map() function to convert a list of temperatures in Celsius to Fahrenheit:
#         temps_in_celsius = [0, 20, 30, 40]
#         Formula: F = C * 9/5 + 32
temps_in_celsius = [0, 20, 30, 40]
print(list(map(lambda x: x * 9/5 + 32,temps_in_celsius)))