class employee:
    def __init__(self , name, id):
        self.name = name
        self.id = id

    def show_details(self):
        print(f'Employee id and name is: {self.id}, {self.name}')

class programmer(employee):
    def show_language(self):
        print('Default language is Python')


emp1 = employee('Raj', 11)
emp1.show_details()
emp2 = programmer('Varun', 22)
emp2.show_details()
emp2.show_language()
