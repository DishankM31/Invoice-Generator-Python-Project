print("=== WELCOME TO DM STORE ===\n")
print("MENU:")
print("1. T-shirt   - ₹500")
print("2. Jeans     - ₹1200")
print("3. Shoes     - ₹2000")
print("4. Watch     - ₹1500")
print("5. Exit")

total = 0

while True:
    choice = int(input("\nEnter the item number you want to buy (1-5): "))

    if choice == 1:
        qty = int(input("Enter quantity of T-shirts: "))
        total += 500 * qty
        print(f"Added {qty} T-shirt(s) to cart.")

    elif choice == 2:
        qty = int(input("Enter quantity of Jeans: "))
        total += 1200 * qty
        print(f"Added {qty} Jean(s) to cart.")

    elif choice == 3:
        qty = int(input("Enter quantity of Shoes: "))
        total += 2000 * qty
        print(f"Added {qty} Shoe(s) to cart.")

    elif choice == 4:
        qty = int(input("Enter quantity of Watches: "))
        total += 1500 * qty
        print(f"Added {qty} Watch(es) to cart.")

    elif choice == 5:
        print("\nGenerating your final invoice...\n")
        break

    else:
        print("❌ Invalid choice! Please select a valid item number.")

# Apply GST (5%)
gst = total * 0.05
grand_total = total + gst

print("========== INVOICE ==========")
print(f"Subtotal: ₹{total:.2f}")
print(f"GST (5%): ₹{gst:.2f}")
print(f"Grand Total: ₹{grand_total:.2f}")
print("Thank you for shopping with DM Store! 🙏")