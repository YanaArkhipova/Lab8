import random
#generate n random digits
def generate_numbers(n):
    numbers = []
# Generate random digits from 0 to 9
    for i in range(n):
        number = random.randint(0, 9)

    # Add number to the list
        numbers.append(number)
    return numbers

#save numbers to a file
def save_numbers(numbers, filename):
# Open the file in write mode
    with open(filename, "w") as file:
    # Write each number on a separate line
        for number in numbers:
            file.write(str(number) + "\n")

filename = input("Enter file name: ")
n = int(input("Enter number of digits: "))
#Generate random lottery digits
numbers = generate_numbers(n)
#Save the generated digits into the file
save_numbers(numbers, filename)
