numbers = [10, 20, 30, 40, 50]

target = int(input("Enter the target number:"))

index = -1

for i in range(len(numbers)):
    if numbers[i] == target:
        index = i
        break

if index == -1:
    print("Index not found")
else:
    print("Index", index)
