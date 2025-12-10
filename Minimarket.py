import time
from colorama import Fore, init 
import sys

init(autoreset=True)

loading_text = "Loading"
dots = ["", ".", "..", "...", "....", "....."]

for i in range(10):
    sys.stdout.write("\r" + Fore.YELLOW + loading_text + dots[i % len(dots)])
    sys.stdout.flush()
    time.sleep(0.1)
print("\n")

users = [
    {"username": "user1", "password": "123", "balance": 50, "failed_attempts": 0, "lock_until": None},
]

print(Fore.CYAN + "===== WELCOME TO MINIMARKET SYSTEM =====\n")

logged_user = None
dots = ["", ".", "..", "...", "....", "....."]

while logged_user is None:

    username = input(Fore.BLUE + "Username: ")
    user_found = None

    for u in users:
        if u["username"] == username:
            user_found = u

    if user_found is None:
        print(Fore.RED + " User not found.\n")
        continue

    now = time.time()
    if user_found["lock_until"] is not None and now < user_found["lock_until"]:
        wait = int(user_found["lock_until"] - now)
        print(Fore.RED + f" Account locked Try again after {wait}s.\n")
        continue

    password = input(Fore.BLUE + "Password: ")

    for i in range(8):
        sys.stdout.write("\r" + Fore.CYAN + "Checking" + dots[i % len(dots)])
        sys.stdout.flush()
        time.sleep(0.1)
    print()

    if password == user_found["password"]:
        print(Fore.GREEN + "\n Login successful!\n")

        for i in range(10):
            sys.stdout.write("\r" + Fore.GREEN + "Loading dashboard" + dots[i % len(dots)])
            sys.stdout.flush()
            time.sleep(0.1)
        print("\n")

        user_found["failed_attempts"] = 0
        user_found["lock_until"] = None
        logged_user = user_found

    else:
        user_found["failed_attempts"] += 1
        print(Fore.RED + " Wrong password")

        if user_found["failed_attempts"] >= 3:
            user_found["lock_until"] = time.time() + 10
            print(Fore.RED + " Too many attempts Account locked for 10s.\n")
        else:
            print(Fore.YELLOW + " Try again.\n")

products = {
    "Beverages": [
        {"id": 1, "name": "Cola", "price": 2},
        {"id": 2, "name": "Water", "price": 1},
        {"id": 3, "name": "Juice", "price": 3}
    ],
    "Snacks": [
        {"id": 1, "name": "Chips", "price": 1.5},
        {"id": 2, "name": "Chocolate", "price": 2.5}
    ],
    "Clothes": [
        {"id": 1, "name": "T-Shirt", "price": 12},
        {"id": 2, "name": "Hoodie", "price": 35},
        {"id": 3, "name": "Cap", "price": 8}
    ],
    "Toys": [
        {"id": 1, "name": "Lego Set", "price": 25},
        {"id": 2, "name": "Toy Car", "price": 10},
        {"id": 3, "name": "Doll", "price": 15}
    ],
    "Electronics": [
        {"id": 1, "name": "Headphones", "price": 40},
        {"id": 2, "name": "Powerbank", "price": 30},
        {"id": 3, "name": "USB Cable", "price": 5}
    ],
    
}

basket = []
favorite = []
history = []

def progress_bar(total_time=2, length=20):
    for i in range(length + 1):
        percent = int((i / length) * 100)
        bar = '■' * int(i) + '□' * int(length - i)
        sys.stdout.write(f'\r{Fore.GREEN}[{bar}] {percent}%')
        sys.stdout.flush()
        time.sleep(total_time / length)
    print("\n")


choice = -1

while choice != 0:

    print(Fore.CYAN + "\n========== MAIN MENU ==========")
    print(Fore.YELLOW + "1" + Fore.WHITE + " - Category")
    print(Fore.YELLOW + "2" + Fore.WHITE + " - Basket")
    print(Fore.YELLOW + "3" + Fore.WHITE + " - Favorites")
    print(Fore.YELLOW + "4" + Fore.WHITE + " - History")
    print(Fore.YELLOW + "5" + Fore.WHITE + " - Settings (change password)")
    print(Fore.YELLOW + "6" + Fore.WHITE + " - Show Balance")
    print(Fore.RED + "0" + Fore.WHITE + " - Exit")

    choice = input(Fore.BLUE + "Choose: ")

    if not choice.isdigit():
        print(Fore.RED + "Invalid choice.\n")
        continue

    choice = int(choice)

    if choice == 1:
        print(Fore.MAGENTA + "\n===== CATEGORIES =====")
        for cat in products:
            print(Fore.CYAN + "- " + cat)

        cat_choice = input(Fore.BLUE + "Enter category: ")

        if cat_choice not in products:
            print(Fore.RED + " Category not found")
            continue

        for i in range(8):
            sys.stdout.write("\r" + Fore.GREEN + "Loading products" + dots[i % len(dots)])
            sys.stdout.flush()
            time.sleep(0.1)
        print("\n")

        print(Fore.MAGENTA + f" {cat_choice.upper()}")
        print("────────────────────────────")
        print(f"{'ID':<3} {'Product':<12} {'Price':<5}")
        for p in products[cat_choice]:
            print(
                Fore.CYAN + f"{str(p['id']):<3} {p['name']:<12} "
                + Fore.GREEN + f"${str(p['price']):<5}"
            )

        pid = input(Fore.BLUE + "Enter product ID: ")

        if not pid.isdigit():
            print(Fore.RED + " Invalid product ID")
            continue

        pid = int(pid)
        selected = None

        for p in products[cat_choice]:
            if p["id"] == pid:
                selected = p

        if selected is None:
            print(Fore.RED + " Product not found")
            continue

        qty = input(Fore.BLUE + "Quantity: ")

        if not qty.isdigit():
            print(Fore.RED + " Invalid quantity")
            continue

        qty = int(qty)

        for i in range(6):
            sys.stdout.write("\r" + Fore.YELLOW + "Adding to basket" + dots[i % len(dots)])
            sys.stdout.flush()
            time.sleep(0.1)
        print()

        line = {
            "category": cat_choice,
            "product": selected["name"],
            "unit": selected["price"],
            "qty": qty,
            "line_total": qty * selected["price"]
        }
        basket.append(line)

        print(Fore.GREEN + "✔ Added to basket")

    
    elif choice == 2:
        print(Fore.MAGENTA + "\n🛒 YOUR BASKET")
        print("────────────────────────────")
        print(f"{'Product':<12} {'Qty':<3} {'Unit':<5} {'Total':<5}")
        total = 0
        for item in basket:
            print(
                Fore.WHITE
                + f"{item['product']:<12} x{str(item['qty']):<3} "
                + f"${str(item['unit']):<5} ${str(item['line_total']):<5}"
            )
            total += item["line_total"]

        print("────────────────────────────")
        print(Fore.YELLOW + f"TOTAL: {total}\n")

        buy = input(Fore.BLUE + "Buy? (yes/no): ")

        if buy.lower() == "yes":
            print(Fore.CYAN + "\n Processing payment...")
            progress_bar(total_time=2, length=20)

            if total > logged_user["balance"]:
                print(Fore.RED + " Not enough balance")
            else:
                logged_user["balance"] -= total
                history.extend(basket)
                basket = []
                print(Fore.GREEN + " Purchase successful")

    
    elif choice == 3:
        print(Fore.MAGENTA + "\n★ FAVORITES")
        print("────────────────────────────")
        for i, item in enumerate(favorite, 1):
            print(Fore.WHITE + f"{i}. {item}")
        print("────────────────────────────")

        print(Fore.YELLOW + "1" + Fore.WHITE + " Add")
        print(Fore.YELLOW + "2" + Fore.WHITE + " Remove")
        print(Fore.YELLOW + "3" + Fore.WHITE + " Show all")

        f = input(Fore.BLUE + "Choose: ")

        if f == "1":
            item = input("Item name: ")
            favorite.append(item)
            print(Fore.GREEN + " Added")
        elif f == "2":
            item = input("Remove item: ")
            if item in favorite:
                favorite.remove(item)
                print(Fore.GREEN + " Removed")
        elif f == "3":
            print(Fore.WHITE + str(favorite))

    elif choice == 4:
        print(Fore.MAGENTA + "\n HISTORY")
        print("────────────────────────────")
        history_total = 0
        for h in history:
            print(Fore.WHITE + f"{h['product']:<12} x{h['qty']:<3} ${str(h['line_total']):<5}")
            history_total += h['line_total']
        print("────────────────────────────")
        print(Fore.YELLOW + f"TOTAL SPENT: {history_total}")

    elif choice == 5:
        old = input(Fore.BLUE + "Old password: ")

        if old == logged_user["password"]:
            new = input(Fore.BLUE + "New password: ")

            if len(new) < 3:
                print(Fore.RED + " Password too short")
                continue

            for i in range(10):
                sys.stdout.write("\r" + Fore.CYAN + "Updating password" + dots[i % len(dots)])
                sys.stdout.flush()
                time.sleep(0.1)
            print("\n")

            logged_user["password"] = new
            print(Fore.GREEN + " Password changed")
        else:
            print(Fore.RED + " Wrong password.")

    
    elif choice == 6:
        print(Fore.GREEN + f"\nBalance: {logged_user['balance']}")

    elif choice == 0:
        print(Fore.YELLOW + "\n Goodbye")
