import random

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.shielded = False
        self.evading = False

    def attack(self, opponent):
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)

        if opponent.evading:
            print(f"{opponent.name} evaded the attack!")
            opponent.evading = False
            return

        if opponent.shielded:
            print(f"{opponent.name}'s shield blocked the attack!")
            opponent.shielded = False
            return

        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    
    def heal(self):
        heal_amount = random.randint(15, 30)
        self.health += heal_amount

        
        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} heals for {heal_amount} health!")
        print(f"Current health: {self.health}/{self.max_health}")

    def display_stats(self):
        print("\n--- Character Stats ---")
        print(f"Name: {self.name}")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Attack Power: {self.attack_power}")


class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def power_strike(self, opponent):
        damage = random.randint(35, 50)
        opponent.health -= damage
        print(f"{self.name} uses Power Strike for {damage} damage!")

    def battle_cry(self):
        self.attack_power += 5
        print(f"{self.name} uses Battle Cry! Attack power increased!")


class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    
    def fireball(self, opponent):
        damage = random.randint(40, 55)
        opponent.health -= damage
        print(f"{self.name} casts Fireball for {damage} damage!")

    
    def mana_burst(self):
        self.health += 10

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} uses Mana Burst and restores 10 health!")

class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)

    
    def quick_shot(self, opponent):
        damage1 = random.randint(15, 25)
        damage2 = random.randint(15, 25)
        total_damage = damage1 + damage2

        opponent.health -= total_damage

        print(f"{self.name} uses Quick Shot!")
        print(f"Two arrows deal {total_damage} total damage!")

    
    def evade(self):
        self.evading = True
        print(f"{self.name} prepares to evade the next attack!")


class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=20)

    def holy_strike(self, opponent):
        damage = random.randint(30, 45)
        opponent.health -= damage

        print(f"{self.name} uses Holy Strike for {damage} damage!")

    def divine_shield(self):
        self.shielded = True
        print(f"{self.name} activates Divine Shield!")


class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=180, attack_power=18)

    def regenerate(self):
        heal_amount = random.randint(5, 15)
        self.health += heal_amount

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} regenerates {heal_amount} health!")
        print(f"{self.name}'s health: {self.health}/{self.max_health}")

    def dark_magic(self, opponent):
        damage = random.randint(20, 35)

        if opponent.evading:
            print(f"{opponent.name} evaded the Dark Magic attack!")
            opponent.evading = False
            return

        if opponent.shielded:
            print(f"{opponent.name}'s shield blocked the Dark Magic!")
            opponent.shielded = False
            return

        opponent.health -= damage
        print(f"{self.name} uses Dark Magic for {damage} damage!")


def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)

    elif class_choice == '2':
        return Mage(name)

    elif class_choice == '3':
        return Archer(name)

    elif class_choice == '4':
        return Paladin(name)

    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)


def battle(player, wizard):

    while wizard.health > 0 and player.health > 0:

        print("\n========================")
        print("YOUR TURN")
        print("========================")

        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)

        elif choice == '2':

            if isinstance(player, Warrior):
                print("1. Power Strike")
                print("2. Battle Cry")

                ability = input("Choose ability: ")

                if ability == '1':
                    player.power_strike(wizard)

                elif ability == '2':
                    player.battle_cry()

            elif isinstance(player, Mage):
                print("1. Fireball")
                print("2. Mana Burst")

                ability = input("Choose ability: ")

                if ability == '1':
                    player.fireball(wizard)

                elif ability == '2':
                    player.mana_burst()

            elif isinstance(player, Archer):
                print("1. Quick Shot")
                print("2. Evade")

                ability = input("Choose ability: ")

                if ability == '1':
                    player.quick_shot(wizard)

                elif ability == '2':
                    player.evade()

            elif isinstance(player, Paladin):
                print("1. Holy Strike")
                print("2. Divine Shield")

                ability = input("Choose ability: ")

                if ability == '1':
                    player.holy_strike(wizard)

                elif ability == '2':
                    player.divine_shield()

        elif choice == '3':
            player.heal()

        elif choice == '4':
            player.display_stats()
            wizard.display_stats()
            continue

        else:
            print("Invalid choice.")
            continue

        if wizard.health <= 0:
            break

        print("\n========================")
        print("WIZARD'S TURN")
        print("========================")

        wizard.regenerate()

        wizard_action = random.randint(1, 2)

        if wizard_action == 1:
            wizard.attack(player)
        else:
            wizard.dark_magic(player)

        if player.health <= 0:
            player.health = 0
            print(f"\n{player.name} has been defeated!")
            break

    
    if wizard.health <= 0:
        print(f"\n🏆 Victory! {player.name} defeated {wizard.name}!")

    elif player.health <= 0:
        print(f"\n💀 Defeat! {wizard.name} has conquered the kingdom!")


def main():
    print("===================================")
    print("WELCOME TO THE EVIL WIZARD BATTLE!")
    print("===================================")

    player = create_character()
    wizard = EvilWizard("The Dark Wizard")

    print(f"\nA wild {wizard.name} appears!")
    battle(player, wizard)


if __name__ == "__main__":
    main()