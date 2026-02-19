class Warrior:
    def attack(self):
        print('Sword Slash')

class Mage:
    def attack(self):
        print('Fireball')

class Archer:
    def attack(self):
        print('Arrow Shot')

person1 = Mage()
person2 = Archer()

person1.attack()
person2.attack()