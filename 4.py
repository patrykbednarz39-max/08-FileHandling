with open('pets.txt', 'r') as file:
    word_count = 0
    for line in file:
        print(line, end="")
        words = line.split()
        word_count += len(words)


print("\nTotal number of words:", word_count)

