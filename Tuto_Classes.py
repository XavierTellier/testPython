class GameCharacter:
    def __init__(self, name, health=50, strength=30, defence=20):
        self.name = name
        self.health = health
        self.strength = strength
        self.defence = defence

    def attack(self, victim):
        victim.health = victim.health - self.strength
        print(f"Bam! {self.name} attacked {victim.name}.", 
             f"{victim.name}'s health is now {victim.health}")

    def defend(self, attacker):
        attacker.health = attacker.health - self.strength * 0.25
        print(f"{self.name} defended against {attacker.name}.",
             f"{attacker.name}'s health is now {attacker.health}")

    def __str__(self):
        return (f"{self.name} is a GameCharacter (health: {self.health}, "
                f"strength: {self.strength}, defence: {self.defence})"
               )


class Villain(GameCharacter):
    def __init__(self, name, health=50, strength=30, defence=20, evilness=50):
        # call the constructor of the superclass
        super().__init__(name, health, strength, defence)
        self.evilness = evilness

    def evil_laugh(self):
        print("Heheheheheeeeee!!")    

    def __str__(self):
        return (super().__str__().replace("GameCharacter", "Villain").replace(")", ",") 
                + f" evilness: {self.evilness})" 
               )

boy = GameCharacter("Boy", 100, 20, 10)
evilman = Villain("Killer", 30, 50, 40, 100)
print(boy)
print(evilman)
evilman.attack(boy)
boy.defend(evilman)

evilman.evil_laugh()  # You should get an error here.