"""
Interactive Calculator & Unit Converter (CLI)
Features: arithmetic, currency conversion, unit conversion.
"""

# ---------- Conversion data ----------

# Hardcoded rates relative to 1 USD (a real app would fetch live rates from an API)
CURRENCY_RATES = {
    "USD": 1.0,
    "INR": 83.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 150.0,
    "AUD": 1.52,
}

# Each unit is stored as "how many base units it equals"
LENGTH = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
          "inch": 0.0254, "ft": 0.3048, "yard": 0.9144, "mile": 1609.344}   # base: metre
WEIGHT = {"mg": 0.000001, "g": 0.001, "kg": 1.0,
          "oz": 0.0283495, "lb": 0.453592}                                  # base: kilogram
TEMPERATURE = ["C", "F", "K"]


# ---------- Input helpers ----------

def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("  Invalid number. Please try again.")


def choose_from(options, prompt):
    """Ask the user to pick one option (case-insensitive). Returns the option or None to cancel."""
    names = {opt.lower(): opt for opt in options}
    print("  Options:", ", ".join(options))
    while True:
        text = input(prompt).strip().lower()
        if text in ("back", "b"):
            return None
        if text in names:
            return names[text]
        print("  Unknown option. Try again (or type 'back').")


def fmt(value):
    """Format numbers nicely (no long trailing decimals)."""
    return f"{value:,.4f}".rstrip("0").rstrip(".")


# ---------- Feature 1: Calculator ----------

def calculator():
    print("\n--- Calculator ---")
    print("Operators: +  -  *  /  **(power)  %(modulus)")
    a = get_number("First number: ")
    op = input("Operator: ").strip()
    b = get_number("Second number: ")

    try:
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = a / b
        elif op == "**":
            result = a ** b
        elif op == "%":
            result = a % b
        else:
            print("  Unsupported operator.")
            return
    except ZeroDivisionError:
        print("  Error: cannot divide by zero.")
        return
    except OverflowError:
        print("  Error: result is too large.")
        return

    print(f"  Result: {fmt(a)} {op} {fmt(b)} = {fmt(result)}")


# ---------- Feature 2: Currency converter ----------

def currency_converter():
    print("\n--- Currency Converter ---")
    amount = get_number("Amount: ")
    if amount < 0:
        print("  Amount cannot be negative.")
        return

    src = choose_from(CURRENCY_RATES, "From currency: ")
    if src is None:
        return
    dst = choose_from(CURRENCY_RATES, "To currency: ")
    if dst is None:
        return

    in_usd = amount / CURRENCY_RATES[src]
    result = in_usd * CURRENCY_RATES[dst]
    print(f"  {fmt(amount)} {src} = {fmt(result)} {dst}")
    print("  (Rates are fixed sample values, not live.)")


# ---------- Feature 3: Unit converter ----------

def convert_temperature(value, src, dst):
    # Convert to Celsius first
    if src == "C":
        celsius = value
    elif src == "F":
        celsius = (value - 32) * 5 / 9
    else:  # K
        celsius = value - 273.15

    if dst == "C":
        return celsius
    if dst == "F":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def convert_with_factors(value, src, dst, table):
    return value * table[src] / table[dst]


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Length\n2. Weight\n3. Temperature\n4. Back")
    choice = input("Choose category: ").strip()

    if choice == "1":
        table, name = LENGTH, "length"
    elif choice == "2":
        table, name = WEIGHT, "weight"
    elif choice == "3":
        table, name = None, "temperature"
    elif choice == "4":
        return
    else:
        print("  Invalid choice.")
        return

    value = get_number("Value: ")
    options = TEMPERATURE if table is None else list(table)

    src = choose_from(options, "From unit: ")
    if src is None:
        return
    dst = choose_from(options, "To unit: ")
    if dst is None:
        return

    if table is None:
        if src == "K" and value < 0:
            print("  Error: Kelvin cannot be below 0.")
            return
        result = convert_temperature(value, src, dst)
    else:
        result = convert_with_factors(value, src, dst, table)

    print(f"  {fmt(value)} {src} = {fmt(result)} {dst}")


# ---------- Main menu ----------

def main():
    print("=== Interactive Calculator & Unit Converter ===")
    while True:
        print("\nMain Menu")
        print("1. Calculator")
        print("2. Currency Converter")
        print("3. Unit Converter")
        print("4. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            calculator()
        elif choice == "2":
            currency_converter()
        elif choice == "3":
            unit_converter()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter 1-4.")


if __name__ == "__main__":
    main()
