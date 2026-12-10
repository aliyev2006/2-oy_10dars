tasks = []

while True:
    print("\n1. Qo'shish  2. O'chirish  3. Tekshirish  4. Soni  5. Tozalash  0. Chiqish")
    choice = input("Tanlang: ")

    if choice == "1":
        task = input("Yangi vazifa: ")
        tasks.append(task)

    elif choice == "2":
        task = input("O'chiriladigan vazifa: ")
        if task in tasks:
            tasks.remove(task)
        else:
            print("Bunday vazifa yo'q")

    elif choice == "3":
        task = input("Tekshiriladigan vazifa: ")
        if task in tasks:
            print("Vazifa ro'yxatda bor")
        else:
            print("Vazifa ro'yxatda yo'q")

    elif choice == "4":
        print("Vazifalar soni:", len(tasks))

    elif choice == "5":
        tasks.clear()

    elif choice == "0":
        break

    else:
        print("Noto'g'ri tanlov")

    print(tasks)
