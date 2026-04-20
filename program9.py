text = input("Enter a string: ")
words = text.split()

print(f"Split words: {words}")
joined = "-".join(words)

print(f"Joined with hyphens: {joined}")