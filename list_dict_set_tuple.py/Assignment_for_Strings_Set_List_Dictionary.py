# 1.Email Validator:
# Given a list of email strings, filter only valid emails.
# Rules:
# - Must contain exactly one '@'
# - Domain must contain at least one '.'
# - No spaces allowed
# Return list of valid emails.

email_list = ["vish@gmail.com","saini@gmail.com", "rahul@@gmail.com"]

valid_email = []
invalid_email = []

# for i in email_list:
#     print(i)
#     for j in i:
#         if j == ' ' or j.count('@') > 1 or j.count('.') >1:
#             invalid_email.append(i)
#             print('invalid email')
        # else:
            # valid_email.append(i)
# print(valid_email)
# for email in email_list:
#     if "." in email.split('@')[1] and email.count("@") == 1 and " " not in email:
#         valid_email.append(email)
#     else:
#         invalid_email.append(email)

# print(valid_email)
    
# for email in email_list:
#     if email.count('@') == 1 and '.' in email.split("@")[1] and ' ' not in email:
#         valid_email.append(email)
#     else:
#         invalid_email.append(email)

# print('valid email: ',valid_email)
# print(invalid_email)


# Password Strength Checker:
# Check if password:
# - At least 8 characters
# - Contains uppercase
# - Contains lowercase
# - Contains number
# - Contains special character
# Return 'Strong' or 'Weak'.


passwords = "12345@Gmailcom"


for password in passwords:
        if len(password) >= 8 and password.isupper() and password.islower():
            print('strong passoword')
        # else:
            #  print('weak password')
    



# passwords = "15@Gcom"
# for digit in passwords

# special_characters = "!@#$%^&*(),.?\":{}|<>"

# has_upper = False
# has_lower = False
# has_digit = False
# has_special = False

# for password in passwords:
#             if password.isupper():
#                 has_upper = True
#             elif password.islower():
#                 has_lower = True
#             elif password.isdigit():
#                   has_digit =True
#             elif password in special_characters:
#                   has_special = True

# if (len(passwords) >= 8 and
#         has_upper and
#         has_lower and
#         has_digit and
#         has_special) :
#       print("strong")
# else:
#       print('weak')

# passwords = ["12345@Gmailcom", "1111gmailcom"]

# for password in passwords:
#     has_upper = any(char.isupper() for char in password)
#     has_lower = any(char.islower() for char in password)
#     has_digit = any(char.isdigit() for char in password)
#     has_special = any(not char.isalnum() for char in password)

#     if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
#         print(password, "→ Strong Password")
#     else:
#         print(password, "→ Weak Password")

# passwords = ["12345@Gmailcom", "1111gmailcom",'fhfhf7676']

# special_characters = "!@#$%^&*(),.?\":{}|<>"

# for password in passwords:
    
#     has_upper = any(c.isupper() for c in password)
#     has_lower = any(c.islower() for c in password)
#     has_digit = any(c.isdigit() for c in password)
#     has_special = any(c in special_characters for c in password)
    
#     if (len(password) >= 8 and 
#         has_upper and 
#         has_lower and 
#         has_digit and 
#         has_special):
#         print(password, "→ Strong Password")
#     else:
#         print(password, "→ Weak Password")

# Slug Generator:
# Convert 'Full Stack Developer Course 2026!'
# Into 'full-stack-developer-course-2026'
# Rules:
# - Lowercase
# - Remove special characters
# - Replace spaces with '-'

# heading = 'Full Stack Developer Course 2026!'

# special_characters = "!@#$%^&*(),.?\":{}|<>"


# heading = 'Full Stack Developer Course 2026!'
# heading = heading.lower()

# converted = ""

# for i in heading:
#     if i == ' ':
#         converted = converted + "-"
#     elif i.isalnum():
#         converted = converted + i #i.isalnum() → keeps letters & numbers

# print(converted)

# Remove Duplicate Orders:
# Given [101, 102, 103, 101, 104, 102]
# Remove duplicates but maintain order.

num = [101, 102, 103, 101, 104, 102]

# print(dict.fromkeys(num))
# print(list(dict.fromkeys(num)))
# unique_list = []
# for digit in num:
#     if digit not in unique_list:
#         unique_list.append(digit)

# print(unique_list)

# convert_into_set = set()
# unique_num = []

# for digit in num:
#     if digit not in convert_into_set:
#         unique_num.append(digit)
#         convert_into_set.add(digit)

# print(unique_num)
# print(convert_into_set)

# Top 2 Most Sold Products:
# Given ['laptop', 'mobile', 'laptop', 'tablet', 'mobile', 'laptop']
# Find top 2 most sold products.

# from collections import Counter

# products = ['laptop', 'mobile', 'laptop', 'tablet', 'mobile', 'laptop']

# count = Counter(products)

# print(count.most_common(2))

product_list = ['laptop', 'mobile', 'laptop', 'tablet', 'mobile', 'laptop']

# count = {}

# for product in product_list:
#     if product in count:
#         count[product] += 1
#     else:
#         count[product] =1

# print(count)


# Flatten Nested List:
# Input: [[1,2], [3,4], [5,6]]
# Output: [1,2,3,4,5,6]

# flat = [[1,2], [3,4], [5,6]]

# flat_list = []

# for i in flat:
#     for j in i:
#         print(j)
#         flat_list.append(j)

# print(flat_list)

# Student Score Analytics:
# Given [45, 78, 90, 32, 88, 76, 90]
# Return highest, lowest, average, and second highest score.

# score = [45, 78, 90, 32, 88, 76, 90]

# highest = max(score)
# lowest = min(score)
# average = sum(score) / len(score)

# score.sort()

# print(score)

# second_highest = score[-2]

# print("Highest:", highest)
# print("Lowest:", lowest)
# print("Average:", average)
# print("Second Highest:", second_highest)

# Store Coordinates:
# Given (28.6139, 77.2090)
# - Why should coordinates be tuple and not list?
# - Write function to calculate distance between two coordinate tuples

# def calculate_distance(x,y):
#     return x-y

# print(calculate_distance(28.6139, 77.2090))

# Tuples are immutable (cannot change).
# Lists are mutable (can change).
# Tuples are slightly faster than lists because:
# They are immutable
# Less memory overhead
# locations = {
#     (28.6139, 77.2090): "Delhi"
# }
# Lists cannot be dictionary keys


# Product Records:
# Given list of tuples:
# ('Laptop', 50000, 'Electronics')
# ('Shoes', 2000, 'Fashion')
# ('Mobile', 30000, 'Electronics')
# Find all electronics products and most expensive product.

records = ( ('Laptop', 50000, 'Electronics'),
('Shoes', 2000, 'Fashion'),
('Mobile', 30000, 'Electronics'))

# electronic_item = []
# for tuple in records:
#     for item in tuple:
#         if item == "Electronics":
#             electronic_item.append(tuple[:2])

# print(electronic_item)

# most_expensive = electronic_item[0]

# for item in electronic_item:
#     if item[1] > most_expensive[1]:
#         most_expensive = item

# print(most_expensive)

# Common Users Between Platforms:
# Instagram: {'rahul', 'amit', 'priya'}
# Facebook: {'amit', 'neha', 'rahul'}
# Find common users, only Instagram users, and users in either platform.

Instagram= {'rahul', 'amit', 'priya'}
Facebook= {'amit', 'neha', 'rahul'}

# common_users = Instagram.intersection(Facebook)
# print(common_users)

# only_instagram = Instagram.difference(Facebook)
# either_platform = Instagram.union(Facebook)


# Remove Duplicate Tags:
# Given ['python', 'django', 'api', 'python', 'backend']
# Remove duplicates using set and convert back to list.

# data = ['python', 'django', 'api', 'python', 'backend']
# dup_removed = list(set(data))
# print(dup_removed)

# Permission System:
# Admin: {'read', 'write', 'delete'}
# Editor: {'read', 'write'}
# Check if editor is subset of admin and find extra permission admin has.

# admin = {'read', 'write', 'delete'}
# editor = {'read', 'write'}

# is_subset = editor.issubset(admin)
# print("Is Editor subset of Admin?", is_subset)
# is_subset = editor <= admin
# extra_permissions = admin - editor
# print("Extra permissions Admin has:", extra_permissions)

# 14. User Login Attempts Tracker:
# Given ['deepanshi', 'amit', 'deepanshi', 'rahul', 'amit', 'deepanshi']
# Create dictionary counting login attempts per user.

# users = ['deepanshi', 'amit', 'deepanshi', 'rahul', 'amit', 'deepanshi']

# login_count = {}

# for user in users:
#     if user not in login_count:
#             login_count[user] = 1
#     else:
#           login_count[user] +=1

# print(login_count)

# 15. E-commerce Cart System:
# Cart: {'laptop': 1, 'mobile': 2, 'tablet': 1}
# Prices: {'laptop': 50000, 'mobile': 20000, 'tablet': 30000}
# Calculate total cart value.

cart = {'laptop': 1, 'mobile': 2, 'tablet': 1}
prices = {'laptop': 50000, 'mobile': 20000, 'tablet': 30000}


# total_cart_value = 0
# for item , quantity in cart.items():
#       price = prices[item]
#       total_cart_value = total_cart_value +quantity*price

# print(total_cart_value)

# cart_product_price = {}

# for item , quantity in cart.items():
#     price = prices[item]
#     cart_product_price[item] = price*quantity

# print(cart_product_price)

inventory = {
    'Apples': 50,
    'Bananas': 5,
    'Oranges': 12,
    'Mangoes': 2
}

# low_stock = {}

# for item,quantity in inventory.items():
#       if quantity < 10:
#             low_stock[item] = quantity
# print(low_stock)

employees = [
    {'name': 'Amit', 'dept': 'Tech', 'salary': 50000},
    {'name': 'Neha', 'dept': 'HR', 'salary': 45000}
]

for employee in employees:
    if employee['dept'] == 'Tech':
         employee['salary'] += employee['salary'] * 10/100

print(employees)
                