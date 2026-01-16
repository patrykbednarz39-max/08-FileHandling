def file_statistics(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()


            lines = text.splitlines()
            words = text.split()
            characters = len(text)

            print(f"File name: {filename}")
            print(f"Number of lines: {len(lines)}")
            print(f"Number of characters: {characters}")
            print(f"Number of words: {len(words)}")

    except FileNotFoundError:
        print("Error: File does not exist.")

# get file name from user
filename = input("Enter file name: ")
file_statistics(filename)
