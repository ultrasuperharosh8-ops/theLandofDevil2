from logging import info
import time
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class product:
    def __init__(self, cost, name):
        self._cost = cost
        self._name = name
    def info(self):
        print(self._name, ": ")
        print("Cost - ", self._cost)
    def check_if_affordable(self, wallet):
        if wallet >= self._cost:
            return True
        else:
            return False
    def taking_pay(self, wallet):
        return wallet - self._cost
class weapons(product):
    def __init__(self, cost, name, damage):
        super().__init__(cost, name)
        self.__damage = damage
    def info(self):
        super().info()
        print("Damage - ", self.__damage)
    def handing_product(self):
        return self.__damage
class poisons(product):
    def __init__(self, cost, name, amount):
        super().__init__(cost, name)
        self.__HP = amount
    def info(self):
        super().info()
        print("HP - ", self.__HP)
    def handing_product(self):
        return self.__HP
def purchase_confirmation(product, wallet):
    product.info()
    print("Your wallet - ", wallet)
    print("Do you confirm the purchase? (Y/N)")
    a = input()
    if a == "Y":
        if product.check_if_affordable(wallet):
            print("Purchase complete!")
            return True
        else:
            print("Not enough money!")
    else:
        print("Offer was declined by buyer")
    return False
with open("temp.txt", "r") as username_get:
    username = username_get.read()
    print(username)
    username_get.close()
with open(username + ".txt", "r", encoding="UTF-8") as stats_get:
    file_content = stats_get.read().split()
player_weapon = int(file_content[0])
player_health = int(file_content[1])
money = int(file_content[2])
while True:
    print("Welcome to the shop!")
    print("You've got ", money, " amount of gold")
    print("1 - buy weapons\n2 - buy health poisons\n3 - quit")
    a = input()
    if a == "1":
        while True:
            weaponary = [15, 25, 50, 120, 250]
            prices = [10, 40, 100, 250, 1000]
            products = []
            names = ["Rusty sable", "Battle scarred sword", "Just forged one", "Baron Erich's sword", "Annihilator"]
            for i in range(5):
                products.append(weapons(prices[i], names[i], weaponary[i]))
                print(i + 1, names[i], " - ", prices[i], " gold")
            print("6 - quit")
            b = int(input())
            if b == 6:
                break
            products[b-1].info()
            if purchase_confirmation(products[b-1], money):
                player_weapon = products[b-1].handing_product()
                money = products[b-1].taking_pay(money)
    if a == "2":
        while True:
            poisonary = [120, 150, 200, 300, 500]
            prices = [20, 50, 150, 260, 400]
            names = ["Boiled water", "Honey", "Saviour Schnapps", "Healing poison", "Dr. Angus's godly poison"]
            products = []
            for i in range(5):
                products.append(poisons(prices[i], names[i], poisonary[i]))
                print(i + 1, names[i], " - ", prices[i], " gold")
            print("6 - quit")
            b = int(input())
            if b == 6:
                break
            products[b-1].info()
            if purchase_confirmation(products[b-1], money):
                player_health = products[b-1].handing_product()
                money = products[b-1].taking_pay(money)
    if a == "3":
        break
with open(username + ".txt", "w", encoding="UTF-8") as save_data:
    save_data.write(str(player_weapon) + " " + str(player_health) + " " + str(money) + " " + file_content[3])
    exit(0)