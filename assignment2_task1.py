# assignment 2 - Task 1
# Name:
# Collaborators:


# ---------- Task 1: Exhibition Poster Pattern ----------

# Scenario:
#     1. You're creating ASCII art patterns for CalArts exhibition posters.
#     2. You need to print different patterns using for loops.

# What your program should do:
#     1. Print a pattern using stars (*) based on the number of rows.
#     2. Each row should have an increasing number of stars.
#     3. For example, if rows = 5, print:
#         *
#         **
#         ***
#         ****
#         *****

# Sample run:
# *
# **
# ***
# ****
# *****
"""
    MUSIC TECH MFA EXTENSION: (Optional for BFA)
    Create a "triangle of triangles" pattern where each row contains
    multiple small triangles side by side.

    For size = 3, the pattern should look like:

    *
    **
    ***

    *   *
    **  **
    *** ***

    *   *   *
    **  **  **
    *** *** ***

    What this means:
    • Row 1: Contains 1 triangle (with 3 lines: *, **, ***)
    • Row 2: Contains 2 triangles side by side
    • Row 3: Contains 3 triangles side by side
    • Each small triangle is the same size (3 rows of stars)
    • Each small triangle is separated by a space
    • Each row of small triangle is separated by a new line (empty line)

    HINT: You'll need nested loops:
    • Outer loop: which row of triangles (1 to size)
    • Middle loop: which line within the small triangle (1 to size)
    • Inner loop: how many triangles to print on this line
    • Use print() with no arguments between rows of triangles for blank lines
"""

# Rules / constraints:
#     • Use a for loop with range()
#     • Use string multiplication (e.g., "*" * 3 creates "***")
#     • Print each row on a new line

rows = 5

# --- YOUR CODE GOES HERE ---
rows = 5

# ---------- Basic Triangle ----------
print("Basic triangle:")
for i in range(1, rows + 1):
    print("*" * i)

print("\n") 

# ---------- Triangle of Triangles ----------
size = 3  # Each small triangle has 3 rows

print("Triangle of triangles:")
for row in range(1, size + 1):  
    for line in range(1, size + 1):  
        for triangle in range(row):  
            print("*" * line, end=" ") 
        print() 
