s = input("Enter string: ")
vowels = set("aeiouAEIOU")
found = set()
for ch in s:
    if ch in vowels:
        found.add(ch)
print("Vowels found:", found)
