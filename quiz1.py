MENU = {
    'A': ('Coffee', 80),
    'B': ('Tea', 50),
    'C': ('Sandwich', 120)
}


def main():
    print("=== SNACK SHACK ===")
    rush_hour = input("Is it rush hour? (Y/N): ").upper() == 'Y'
    num_customers = int(input("How many customers do you have? (1 - 20): "))
    num_customers = num_customers if 1 <= num_customers <= 20 else 10

    total_revenue = 0
    orders_count = 0
    coffee_qty_sold = tea_qty_sold = sandwich_qty_sold = 0

    for i in range(num_customers):
        print(f"\nCustomer #{i + 1}:")
        items = input("Item Code (A/B/C): ").upper()
        quantity = int(input("Quantity: "))

        if items not in MENU or quantity <= 0:
            print("Invalid entry")
            continue

        price_each = MENU[items][1]
        subtotal = price_each * quantity

        if quantity >= 3:
            subtotal *= 0.95

        if (i + 1) % 5 == 0:
            subtotal -= 20
            if subtotal < 0:
                subtotal = 0

        if rush_hour:
            subtotal *= 1.05

        subtotal = round(subtotal, 2)
        total_revenue += subtotal
        orders_count += 1

        if items == 'A':
            coffee_qty_sold += quantity
        elif items == 'B':
            tea_qty_sold += quantity
        elif items == 'C':
            sandwich_qty_sold += quantity

        print(f"Order total: ₱{subtotal:.2f}")

    while True:
        add_customer = input("Add another customer? (Y to add, X to exit, anything else to skip): ").upper()
        if add_customer == 'X':
            break
        elif add_customer != 'Y':
            continue

        orders_count += 1
        items = input("Item Code (A/B/C): ").upper()
        quantity = int(input("Quantity: "))

        if items not in MENU or quantity <= 0:
            print("Invalid entry")
            continue

        price_each = MENU[items][1]
        subtotal = price_each * quantity

        if quantity >= 3:
            subtotal *= 0.95

        if orders_count % 5 == 0:
            subtotal -= 20
            if subtotal < 0:
                subtotal = 0

        if rush_hour:
            subtotal *= 1.05

        subtotal = round(subtotal, 2)
        total_revenue += subtotal

        if items == 'A':
            coffee_qty_sold += quantity
        elif items == 'B':
            tea_qty_sold += quantity
        elif items == 'C':
            sandwich_qty_sold += quantity

        print(f"Order total: ₱{subtotal:.2f}")

    print("\n=== DAY SUMMARY ===")
    print(f"Total customers served: {orders_count}")
    print(f"Total revenue: ₱{total_revenue:.2f}")
    print(f"Coffee sold: {coffee_qty_sold}, Tea sold: {tea_qty_sold}, Sandwich sold: {sandwich_qty_sold}")

    top_seller = "Tie" if (coffee_qty_sold == tea_qty_sold and tea_qty_sold == sandwich_qty_sold) \
        else "Coffee" if coffee_qty_sold >= max(tea_qty_sold, sandwich_qty_sold) \
        else "Tea" if tea_qty_sold >= max(coffee_qty_sold, sandwich_qty_sold) \
        else "Sandwich"

    print(f"Top seller: {top_seller}")
    print("Great day!" if total_revenue >= 2000 else "We’ll do better tomorrow!")


if __name__ == "__main__":
    main()
