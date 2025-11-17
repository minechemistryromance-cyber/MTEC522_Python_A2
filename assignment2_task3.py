# assignment 2 - Task 3
# Name: sandra chang
# Collaborators:


# ---------- Task 3: Unique Character Counter ----------

# Scenario:
#     1. You're analyzing exhibition titles to see which letters appear.
#     2. You want to count how many UNIQUE letters are in a title (ignoring spaces).

# What your program should do:
#     1. Given a string (exhibition title), count unique lowercase letters only.
#     2. Ignore spaces, uppercase letters, and special characters.
#     3. Print the count of unique letters.

# Example:
#     title = "Digital Dreams"
#     After converting to lowercase: "digital dreams"
#     Unique letters: d, i, g, t, a, l, r, e, m, s = 10 unique letters

# Rules / constraints:
#     • Use a for loop to iterate through each character
#     • Use a string variable to store seen characters (like in lecture)
#     • Check if a character is already in the seen string before adding
#     • Use .lower() to convert the title to lowercase first
#     • Only count letters (ignore spaces and punctuation)

# Sample run:
# Analyzing: "Digital Dreams"
# Unique letters: 10

title = "Digital Dreams"

# HINT: Create an empty string called 'seen' to store unique letters
# HINT: Use 'if char not in seen:' to check for uniqueness
# HINT: Use .isalpha() to check if a character is a letter

# --- YOUR CODE GOES HERE ---
title = "Digital Dreams"

# Convert title to lowercase
title_lower = title.lower()

seen = ""  

for char in title_lower:
    if char.isalpha() and char not in seen:
        seen += char

# Print results
print(f"Analyzing: \"{title}\"")
print(f"Unique letters: {len(seen)}")
