# class students:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

# # creating objects
# student1 = students('Rakesh', '22', 'A')
# student2 = students('ravi', '24', 'B')

# print(student1.name, student1.age, student1.grade)
# print(student2.name, student2.age, student2.grade)

istudents = {
    "s1": {"name": "Ayan", "score": 85},
    "s2": {"name": "Nina", "score": 92}
}


for key, value in istudents.items():
    # print(f"{key}:{value}")
    print(key,value["name"])
    # for k, v in value.items():
        # print(k,v)
    