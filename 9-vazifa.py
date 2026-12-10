books = ["Python", "Java", "C++", "JavaScript"]

book = input("Kitob nomini kiriting: ")

if book in books:
    print("Kitob mavjud")
else:
    books.append(book)

print("Kitoblar soni:", len(books))
books.sort()
print(books)
