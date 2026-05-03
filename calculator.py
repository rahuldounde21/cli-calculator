# ============================================================
#  CLI Calculator — A beginner-friendly command-line calculator
# ============================================================

# ── Operation Functions ──────────────────────────────────────

def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return the division of a by b, or an error message if b is zero."""
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


# ── Helper Functions ─────────────────────────────────────────

def show_menu():
    """Print the calculator menu."""
    print("\n" + "=" * 35)
    print("       SIMPLE CLI CALCULATOR")
    print("=" * 35)
    print("  1. Addition       (+)")
    print("  2. Subtraction    (-)")
    print("  3. Multiplication (×)")
    print("  4. Division       (÷)")
    print("  5. Exit")
    print("=" * 35)


def get_number(prompt):
    """
    Ask the user to enter a number.
    Keeps asking until a valid number is provided.
    """
    while True:
        try:
            # Try converting the input to a float
            number = float(input(prompt))
            return number
        except ValueError:
            # Runs if the user types letters or symbols
            print("  ⚠  Invalid input! Please enter a valid number.\n")


# ── Main Program ─────────────────────────────────────────────

def main():
    """Run the calculator in a continuous loop until the user exits."""
    print("\nWelcome to the CLI Calculator!")
    print("Type a menu number and press Enter to continue.")

    while True:
        # Show the menu every cycle
        show_menu()

        # Get the user's menu choice
        choice = input("  Enter your choice (1-5): ").strip()

        # Exit option
        if choice == "5":
            print("\n  Thanks for using CLI Calculator. Goodbye! 👋\n")
            break

        # Validate that choice is one of 1–4
        if choice not in ("1", "2", "3", "4"):
            print("\n  ⚠  Invalid choice! Please enter a number between 1 and 5.")
            continue  # Skip back to the top of the loop

        # Get the two numbers from the user
        print()  # Blank line for readability
        num1 = get_number("  Enter first number  : ")
        num2 = get_number("  Enter second number : ")

        # Perform the chosen operation
        if choice == "1":
            operation = "Addition"
            symbol    = "+"
            result    = add(num1, num2)

        elif choice == "2":
            operation = "Subtraction"
            symbol    = "-"
            result    = subtract(num1, num2)

        elif choice == "3":
            operation = "Multiplication"
            symbol    = "×"
            result    = multiply(num1, num2)

        elif choice == "4":
            operation = "Division"
            symbol    = "÷"
            result    = divide(num1, num2)

        # Display the result
        print("\n" + "-" * 35)
        print(f"  {operation}: {num1} {symbol} {num2}")

        # result could be a string (division-by-zero message) or a float
        if isinstance(result, str):
            print(f"  Result : {result}")
        else:
            # Format whole numbers without decimals (3.0 → 3)
            if result == int(result):
                print(f"  Result : {int(result)}")
            else:
                print(f"  Result : {result:.4f}")

        print("-" * 35)


# ── Entry Point ──────────────────────────────────────────────

# This block runs only when the file is executed directly,
# not when it is imported as a module.
if __name__ == "__main__":
    main()
