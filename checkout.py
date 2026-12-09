
items = []
total = 0

print("Тауарларды енгізіңіз: атауы баға саны")
print("Аяқтау үшін Enter басыңыз")

while True:
    text = input("> ")

    if text == "":
        break

    parts = text.split()

    if len(parts) < 3:
        print("Қате! Атауы, бағасы және саны болуы керек.")
        continue

    name = " ".join(parts[:-2])

    try:
        price = float(parts[-2])
        quantity = int(parts[-1])
    except ValueError:
        print("Қате! Баға мен саны сан болуы керек.")
        continue

    if price < 0:
        print("Қате! Баға теріс болмауы керек.")
        continue

    if quantity <= 0:
        print("Қате! Тауар саны 0-ден үлкен болуы керек.")
        continue

    amount = price * quantity
    total += amount

    items.append([name, price, quantity, amount])


# Чек while циклінен тыс шығарылады
print("\nЧЕК")
print("-" * 40)

for item in items:
    print(
        f"{item[0]:<16} "
        f"{item[2]:>3} x {item[1]:>7.2f} = {item[3]:>9.2f}"
    )

print("-" * 40)

if total >= 30000:
    discount = total * 0.10
elif total >= 10000:
    discount = total * 0.05
else:
    discount = 0

payment = total - discount

print(f"{'Итого:':<24}{total:>16.2f}")
print(f"{'Скидка:':<24}{discount:>16.2f}")
print(f"{'К оплате:':<24}{payment:>16.2f}")
