from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffe = CoffeeMaker()
items = Menu()
money = MoneyMachine()

while True:
    action = input("What would you like? latte/espresso/cappuccino: ")
    if action == "report":
        print(coffe.report())
        print(money.report())
    elif "espresso" or "latte" or "cappuccino":
        order = items.find_drink(action)
        if coffe.is_resource_sufficient(order):
            if money.make_payment(order.cost):
                coffe.make_coffee(order)
    elif action == "off":
        quit()

