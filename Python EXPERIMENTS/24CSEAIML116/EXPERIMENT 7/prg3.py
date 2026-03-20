# Paragraph
text = "Madam Arora teaches malayalam and level civic students"

# Split into words
words = text.split()

# Count words
print("Total words:", len(words))

# Count palindromes
print(sum(w.lower() == w.lower()[::-1] for w in words))

# Print each word reversed
for w in words:
    print(w[::-1])