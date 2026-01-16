# open file to write
with open("powers.txt", "w", encoding="utf-8") as file:
    for i in range(1, 101):
        square = i ** 2
        cube = i ** 3
        line = f"{i},{square},{cube}"
        print(line)          
        file.write(line + "\n")  # write to file
