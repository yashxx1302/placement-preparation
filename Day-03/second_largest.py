
numbers = [12, 25, 45, 62, 87, 96, 58]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

second_largest = None

for num in numbers:
    if num != largest:
        if second_largest is None or num > second_largest:
            second_largest = num

if second_largest is None:
    print("No second largest distinct elements.")
else:
    print("Second largest element:", second_largest)
