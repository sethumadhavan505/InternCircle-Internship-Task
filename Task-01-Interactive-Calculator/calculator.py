"""Interactive calculator, sample currency converter, and unit converter."""


def get_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")


def arithmetic():
    operations = {"+": lambda a, b: a + b, "-": lambda a, b: a - b,
                  "*": lambda a, b: a * b, "/": lambda a, b: a / b if b else None}
    a = get_number("First number: ")
    operator = input("Operation (+, -, *, /): ").strip()
    if operator not in operations:
        print("Unsupported operation.")
        return
    b = get_number("Second number: ")
    result = operations[operator](a, b)
    print("Cannot divide by zero." if result is None else f"Result: {result:g}")


def unit_converter():
    print("\n1. Kilometres to miles\n2. Celsius to Fahrenheit")
    choice = input("Choose conversion: ").strip()
    value = get_number("Enter value: ")
    if choice == "1":
        print(f"{value:g} km = {value * 0.621371:g} miles")
    elif choice == "2":
        print(f"{value:g}°C = {(value * 9 / 5) + 32:g}°F")
    else:
        print("Invalid conversion choice.")


def currency_converter():
    # Demonstration rates only. Replace with current rates before real use.
    rates = {"INR": 1.0, "USD": 83.0, "EUR": 90.0}
    print("\nSample base rates: 1 USD = 83 INR; 1 EUR = 90 INR")
    source = input("From currency (INR/USD/EUR): ").strip().upper()
    target = input("To currency (INR/USD/EUR): ").strip().upper()
    if source not in rates or target not in rates:
        print("Supported currencies: INR, USD, EUR.")
        return
    amount = get_number("Amount: ")
    inr = amount * rates[source]
    print(f"{amount:.2f} {source} = {inr / rates[target]:.2f} {target}")
    print("Note: sample rates are for practice, not live exchange rates.")


def main():
    while True:
        print("\n=== Interactive Calculator ===")
        print("1. Arithmetic  2. Unit conversion  3. Currency conversion  4. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            arithmetic()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            currency_converter()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Choose an option from 1 to 4.")


if __name__ == "__main__":
    main()
