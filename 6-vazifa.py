num1, num2 = int(input("1-son: ")), int(input("2-son: "))

numbers = [num1, num2]

max_num = numbers[0] if numbers[0] > numbers[1] else numbers[1]
print(max_num)
