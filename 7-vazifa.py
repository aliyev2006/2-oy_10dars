contacts = ["Ali", "Vali", "Sardor", "Jasur"]

contact = input("Kontakt nomini kiriting: ").title()

if contact in contacts:
    print("Kontakt topildi")

    answer = input("O'chirilsinmi? (ha/yo'q): ").lower()
    if answer == "ha":
        contacts.remove(contact)

    print(contacts)
else:
    print("Kontakt topilmadi")
