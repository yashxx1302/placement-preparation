text  = input("Enter a string:")

vowels = "aeiou"
count = 0

for char in text:
    if char.lower() in vowels:
        count += 1

print("Total vowels:", count)
