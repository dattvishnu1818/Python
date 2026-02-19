class character:
    def __init__(self, name, health, attack, blood):
        self.name = name
        self.health = health
        self.attack = attack
        self.blood = blood

    def attack_enemy(self):
        print(f'{self.name} attack with power {self.attack} {self.blood}')

warrior = character('Thor',100,50,'red')
mage = character('Iron man',80,95,'blue')
archer = character('spider man',55,60,'yellow')

warrior.attack_enemy()
mage.attack_enemy()
archer.attack_enemy()