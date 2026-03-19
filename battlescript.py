import random
import time
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Entity:
    STAMINA_FOR_HEAL = 4
    def __init__(self, damage, health, stamina):
        self._damage = damage
        self._health = health
        self._maxHealth = health
        self._stamina = stamina
        self._maxStamina = stamina
    def info(self):
        print("Damage: ", self._damage)
        print("Health: ", self._maxHealth)
        print("Stamina: ", self._stamina)
    def attack(self, dice):
        if self._stamina >= 3:
            self._stamina -= 3
            return self._damage * (3 + dice) / 6
        else:
            return False
    def potential_attack(self, dice):
        return self._damage * (3 + dice) / 6
    def take_damage(self, damage):
        self._health = int(self._health - damage)
        if self._health < 0:
            self._health = 0
    def rest(self, val):
        self._stamina += val
        if self._stamina > self._maxStamina:
            self._stamina = self._maxStamina
    def check_if_dead(self):
        if self._health <=0:
            return True
        else:
            return False
    def hp_bar(self):
        remaining = int((self._health / self._maxHealth)* 10)
        bar = ""
        for i in range(remaining):
            bar += "#"
        for i in range(10 - remaining):
            bar += "-"
        return bar
    def show_hp(self):
        return self._health
    def show_max_hp(self):
        return self._maxHealth
    def show_dmg(self):
        return self._damage
    def show_stamina(self):
        return self._stamina
class Player(Entity):
    def __init__(self, damage, health, money, stamina):
        super().__init__(damage, health, stamina)
        self.__money = money
    def info(self):
        super().info()
        print("Money: ", self.__money) 
    def heal(self, dice):
        if self._stamina >= 4:
            self._health = int(self._health + self._maxHealth * dice / 6)
            if self._health > self._maxHealth:
                self._health = self._maxHealth
                self._stamina -= 4
                return True
        else:
            return False
    def potential_heal(self, dice):
        return self._maxHealth * dice / 6
    def maneuver():
        return 1
class Enemy(Entity):
    def __init__(self, damage, health, greet, stamina):
        super().__init__(damage, health, stamina)
        self.__greet = greet
    def greet(self):
        print("-", "\"", self.__greet, "\"")
with open("temp.txt", "r") as username_get:
    username = username_get.read()
    print(username)
    username_get.close()
with open(username + ".txt", "r", encoding="UTF-8") as stats_get:
    file_content = stats_get.read().split()
player = Player(int(file_content[0]), int(file_content[1]), int(file_content[2]), 10)
player.info()
enemy_greet_lines = ["Prepare to die!", "You are a dead man", "I'll skin ye 'live", "Stand ready for my arrival, you worm"]
enemy_HP = random.randint(70, 90)
enemy_dmg = random.randint(15, 25)
enemy = Enemy(enemy_dmg, enemy_HP, random.choice(enemy_greet_lines), 10)
print("\nEnemy ")
enemy.info()
##battle started
enemy.greet()
actions = ["attack", "rest", "attack", "attack"] #making sure he attacks 75% and rests 25%
maneuver_bonus = False
while True:
    print("Your turn!")
    time.sleep(1)
    for i in range(5):
        dice = random.randint(0, 6)
        print(dice)
        time.sleep(0.4)
    time.sleep(0.5)
    print("Coefficent is ", dice)
    if maneuver_bonus == True:
        dice += 1
        print("+1 from maneuver bonus")
        maneuver_bonus = False
    time.sleep(0.1)
    print("1 - deal ", player.potential_attack(dice), " damage to enemy")
    time.sleep(0.1)
    print("2 - heal ", player.potential_heal(dice), " HP")
    time.sleep(0.1)
    print("3 - maneuver, +1 coefficent for next turn")
    print("4 - rest")
    time.sleep(0.1)
    print("5 - leave combat")
    time.sleep(0.1)
    a = input()
    if a == "1":
        if player.show_stamina() >= 3:
            enemy.take_damage(player.attack(dice))
        else:
            print("You tried attacking, but stamina was too low, 1 damage dealt")
            enemy.take_damage(1)
    elif a == "2":
        if player.show_stamina() >= 4:
            player.heal(dice)
        else:
            print("You tried healing, but stamina was too low. 1 stamina gained")
            player.rest(1)
    elif a == "3":
        player.rest(3)
        print("Maneuver also gave you 3 stamina!")
        maneuver_bonus = True
    elif a == "4":
        print("After skipping turn, you gained 5 stamina")
        player.rest(5)
    elif a == "5":
        print("You've escaped combat")
        exit(2)
    time.sleep(0.5)
    if player.check_if_dead() or enemy.check_if_dead():
        if enemy.check_if_dead():
            winner = "player"
        elif player.check_if_dead():
            winner = "enemy"
        break
    print("Enemy turn!")
    time.sleep(3)
    dice = random.randint(0, 6)
    print("Enemy's coefficent: ", dice)
    action = random.choice(actions)
    if action == "attack":
        if enemy.show_stamina() >= 3:
            player.take_damage(enemy.attack(dice))
        else:
            enemy.rest(5)
    elif action == "rest":
        enemy.rest(5)
    player_hp_bar = player.hp_bar()
    enemy_hp_bar = enemy.hp_bar()
    print(username, ": ", player.show_hp(), "/", file_content[1], " ", player_hp_bar, "HP, ", player.show_stamina(), "/10 stamina", enemy.potential_attack(dice), " damage taken")
    print("Foe: ", enemy.show_hp(), "/", enemy.show_max_hp(), " ", enemy_hp_bar, "HP, ", enemy.show_stamina(), "/10 stamina")
    if player.check_if_dead() or enemy.check_if_dead():
        if enemy.check_if_dead():
            winner = "player"
        elif player.check_if_dead():
            winner = "enemy"
        break
    time.sleep(0.5)

if winner == "player":
    print("Victory!\nYou gained")
    time.sleep(0.5)
    print(enemy.show_dmg(), " gold")
    time.sleep(0.5)
    print(enemy.show_max_hp(), " XP")
    gold = int(file_content[2]) + enemy.show_dmg()
    xp = int(file_content[3]) + enemy.show_max_hp()
    with open(username + ".txt", "w", encoding="UTF-8") as save_data:
        save_data.write(file_content[0] + " " + file_content[1] + " " + str(gold) + " " + str(xp))
    exit(0)
elif winner == "enemy":
    print("Loss!")
    exit(1)
