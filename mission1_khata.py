
# Python Mission 1: Grocery Store Due Book


# 1. Function to add due
def add_due(khata, name, amount):

    if amount <= 0:
        return "Amount must be greater than 0"

    if name in khata:
        khata[name] += amount
    else:
        khata[name] = amount

    return khata


# 2. Function to make payment
def pay(khata, name, amount=None):

    if name not in khata:
        return None

    if amount is None:
        amount = khata[name]

    if amount <= 0:
        return "Amount must be greater than 0"

    due = khata[name]

    if amount >= due:
        change = amount - due
        del khata[name]
        return change

    else:
        khata[name] -= amount
        return 0


# 3. Function to calculate total due
def total_due(khata):

    return sum(khata.values())


# 4. Function to find the top debtor
def top_debtor(khata):

    if not khata:
        return None

    return max(khata.items(), key=lambda item: item[1])


# 5. Function to display the report
def report(khata):

    print("\n===== Grocery Store Due Report =====")

    if not khata:
        print("No outstanding dues.")
    else:
        for name, amount in khata.items():
            print(f"{name} : Tk {amount}")

    print("------------------------------")
    print(f"Total Due: Tk {total_due(khata)}")

    print(f"Top Debtor: {top_debtor(khata)}")


# 6. Bonus Function to add multiple dues
def add_many(khata, *entries):

    for name, amount in entries:
        result = add_due(khata, name, amount)

        if isinstance(result, str):
            return result

    return khata


# =================================
#              TEST
# =================================

khata = {}

# Adding dues
add_due(khata, "Rahim", 500)
add_due(khata, "Karim", 1200)
add_due(khata, "Rahim", 300)
add_due(khata, "Sumi", 450)

report(khata)


# Karim pays 700
result = pay(khata, "Karim", 700)
print("Payment Result:", result)
print("Karim's Remaining Due:", khata.get("Karim"))

# # Sumi pays the full amount
result = pay(khata, "Sumi")
print("Payment Result:", result)
print("Sumi's Remaining Due:", khata.get("Sumi"))


# # Rahim pays 1000
result = pay(khata, "Rahim", 1000)
print("Payment Result:", result)
print("Rahim's Remaining Due:", khata.get("Rahim"))


report(khata)


# Jamal tries to make a payment
result = pay(khata, "Jamal", 100)
print("Payment Result:", result)
print("Jamal's Remaining Due:", khata.get("Jamal"))


# # Adding a negative due for Rahim
error = add_due(khata, "Rahim", -50)
print("Error Message:", error)

# # Bonus Test
add_many(
    khata,
    ("Rahim", 500),
    ("Karim", 1200),
    ("Sumi", 450)
)

report(khata)
