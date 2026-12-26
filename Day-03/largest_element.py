numbers = [12, 20, 54, 30, 82, 96]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num
print("Largest number:", largest)
