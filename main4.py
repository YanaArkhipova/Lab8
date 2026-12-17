def read_file():
    with open("lb_8.py/input.txt", "r") as file:
        lines = file.readlines()
    return [line.strip("\n") for line in lines]

print(read_file())
