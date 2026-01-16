with open('it_company.csv', 'r') as file:
    count = 0
    for line in file:
        count += 1
        print(f"{count}: {line}", end="")
        if count % 5 == 0:
            print("Press Enter to continue...")
            input()

