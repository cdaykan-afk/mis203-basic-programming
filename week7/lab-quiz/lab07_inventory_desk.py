products = {
    "101": {"name": "RX 9060 XT", "price": 18000, "stock": 10},
    "102": {"name": "RTX 5060", "price": 16000, "stock": 15}
}

while True:
    choice = input("1.Show 2.Sell 3.Restock 4.Report 5.Exit: ")

    if choice == "1":
        for code in products:
            print(code, products[code]["stock"])

    elif choice == "2":
        code = input("Product code: ")
        amount = int(input("Amount: "))
        if 0 < amount <= products[code]["stock"]:
            products[code]["stock"] -= amount

    elif choice == "3":
        code = input("Product code: ")
        amount = int(input("Amount: "))
        if amount > 0:
            products[code]["stock"] += amount

    elif choice == "4":
        for code in products:
            print(code, products[code])

    elif choice == "5":
        break
