import csv

# słownik gatunek -> plik, tworzony dynamicznie
genre_files = {}

with open("books.csv", "r", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)  # bezpieczne dla pól z przecinkami
    for row in reader:
        genre = row["Genre"]
        if genre not in genre_files:
            filename = f"books_{genre.lower()}.txt"
            genre_files[genre] = filename
        
        with open(genre_files[genre], "a", encoding="utf-8") as f:
            # zapisujemy wszystkie kolumny w tym samym formacie
            f.write(f"{row['Title']},{row['Author']},{row['Genre']}\n")

print("Books saved by genre!")
