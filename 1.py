###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file:
    i = 1
    for line in file:
        print(f"{i}: {line}", end="")
        i += 1


# with open('countries.txt', 'r') as file:
#     for i, line in enumerate(file, start=1):
#         print(f"{i}: {line}", end="")   
