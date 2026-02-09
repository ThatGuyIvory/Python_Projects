from art import logo, coffee_art

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def process_coins():
    """
    Asks user for coin input based on dictionary values, returns a float value
    """
    coins = {
        "quarter": 0.25,
        "dime": 0.10,
        "nickel": 0.05,
        "penny": 0.01,
    }
    inserted_coins = {}
    print("Please insert coins.")
    inserted_coins["quarter"] = int(input("How many quarters?: "))
    inserted_coins["dime"] = int(input("How many dimes?: "))
    inserted_coins["nickel"] = int(input("How many nickels?: "))
    inserted_coins["penny"] = int(input("How many pennies?: "))
    coins_value = 0
    for value in inserted_coins:
        coins_value += inserted_coins[value] * coins[value]
    return coins_value

def check_transaction(type, MENU):
    """
    Checks if user provided enough money for ordered drink, calls process_coins() for calculation
    """
    input_money = process_coins()
    drink_price = MENU[type]["cost"]
    if input_money >= drink_price:
        change = input_money - drink_price
        return True, change
    else:
        return False, 0

def off():
    """
    Ends the program.
    """
    quit()

def report(dictionary):
    """
    Returns the report of all remaining resources
    """
    water = dictionary["water"]
    milk = dictionary["milk"]
    coffee = dictionary["coffee"]
    return f"Water: {water}ml\nMilk: {milk}ml\nCoffee: {coffee}mg"

def make_coffee(type, resources):
    """
    Uses the resources from resources dict to make coffee.
    """
    for resource in MENU[type]["ingredients"]:
        resources[resource] -= MENU[type]["ingredients"].get(resource)

def check_resources(type, resources):
    for resource in resources:
        if MENU[type]["ingredients"][resource] <= resources[resource]:
            return True
        else:
            return resource

profit = 0
print(logo)
while True:
    action = input("What would you like? (espresso/latte/cappuccino):")
    if action == "report":
        print(report(resources))
        print(f"Profit: ${profit}")
    elif action == "off":
        off()
    elif "espresso" or "latte" or "cappuccino":
        if check_resources(action, resources) == True:
            success, change = check_transaction(action, MENU)
            if success:
                profit += MENU[action]["cost"]
                make_coffee(action, resources)
                print("\n" * 40)
                print(coffee_art)
                print(f"Here's your change: ${round(change, 2)}")
                print(f"Here's your {action}, enjoy! ☕")
            else:
                print("Sorry, not enough money. Money refunded.")
        else:
            print(f"Insufficient resources! Not enough {check_resources(action, resources)}")
