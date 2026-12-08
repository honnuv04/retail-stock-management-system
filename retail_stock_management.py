def show_menu():
    print("\n===== RETAIL STOCK MANAGEMENT =====")
    print("1. Add product")
    print("2. View stock")
    print("3. Sell product")
    print("4. Restock product")
    print("5. Update price")
    print("6. Remove product")
    print("7. Exit")


def read_number(prompt, number_type=float):
    try:
        value = number_type(input(prompt))
        return value
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    stock = {}

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            sku = input("Enter SKU: ").strip().upper()
            if not sku:
                print("SKU cannot be empty.")
                continue
            if sku in stock:
                print("This SKU already exists.")
                continue
            name = input("Enter product name: ").strip()
            qty = read_number("Enter quantity: ", int)
            price = read_number("Enter price: ", float)
            if not name or qty is None or price is None:
                print("Product was not added.")
            elif qty < 0 or price < 0:
                print("Quantity and price cannot be negative.")
            else:
                stock[sku] = {"name": name, "quantity": qty, "price": price}
                print("Product added successfully.")

        elif choice == "2":
            if not stock:
                print("No products in stock.")
            else:
                print("\nSKU\tName\t\tQuantity\tPrice")
                for sku, item in stock.items():
                    print(f"{sku}\t{item['name']}\t\t{item['quantity']}\t\tRs. {item['price']:.2f}")

        elif choice in ("3", "4", "5", "6"):
            sku = input("Enter SKU: ").strip().upper()
            if sku not in stock:
                print("Product not found.")
                continue

            if choice == "3":
                qty = read_number("Quantity sold: ", int)
                if qty is not None and qty > 0:
                    if qty <= stock[sku]["quantity"]:
                        stock[sku]["quantity"] -= qty
                        print("Sale recorded.")
                    else:
                        print("Not enough stock available.")
                else:
                    print("Enter a quantity greater than zero.")

            elif choice == "4":
                qty = read_number("Quantity to add: ", int)
                if qty is not None and qty > 0:
                    stock[sku]["quantity"] += qty
                    print("Stock updated.")
                else:
                    print("Enter a quantity greater than zero.")

            elif choice == "5":
                price = read_number("Enter new price: ", float)
                if price is not None and price >= 0:
                    stock[sku]["price"] = price
                    print("Price updated.")
                else:
                    print("Enter a valid non-negative price.")

            elif choice == "6":
                del stock[sku]
                print("Product removed.")

        elif choice == "7":
            print("Thank you. Closing stock management system.")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
