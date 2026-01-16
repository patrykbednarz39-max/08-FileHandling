import re

text = input("Enter text: ")

pattern = r"[aeiouyAEIOUY]"

vowels = re.findall(pattern, text)

print("Number of vowels:", len(vowels))