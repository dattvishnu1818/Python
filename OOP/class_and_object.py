class car:
    def set_deatails(self, brand, color):
        self.brand = brand
        self.color = color

    def show_details(self):
        print(f'This car is {self.color} {self.brand}')

car1 = car()
car1.set_deatails('Tesla' , 'Red')

car2 = car()
car2.set_deatails('BMW', 'Blue')

car1.show_details()
car2.show_details()




