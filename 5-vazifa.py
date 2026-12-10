products = ["Telefon", "Noutbuk", "Planshet", "Televizor"]

product = input("Mahsulot nomini kiriting: ").title()

result = "Mahsulot mavjud" if product in products else "Mahsulot topilmadi"
print(result)
