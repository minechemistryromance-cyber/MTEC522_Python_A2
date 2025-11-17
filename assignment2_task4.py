# assignment 2 - Task 4
# Name: sandra chang
# Collaborators:


# ---------- Task 4: Write a Battery Checker Function ----------

# Scenario:
#     1. You're writing a function to check if a device has enough battery for an event.
#     2. The device drains 8% per hour.
#     3. The event is a certain number of hours long.

# What your program should do:
#     1. Write a function called has_enough_battery(current_percent, hours_needed)
#     2. The function should return True if battery will last, False otherwise.
#     3. Remember: battery drains 8% per hour.

# Example:
#     has_enough_battery(100, 5) → True (needs 40%, have 100%)
#     has_enough_battery(50, 8) → False (needs 64%, only have 50%)

# Rules / constraints:
#     • Write a function with proper parameters
#     • Use arithmetic to calculate battery needed
#     • Return a boolean (True or False)
#     • No loops needed for this task!

"""
    MUSIC TECH MFA EXTENSION: (Optional for BFA)
    Write a second function called time_remaining(current_percent) that
    returns how many hours the device will last.

    Example: time_remaining(80) → 10.0 hours

    HINT: Divide current percent by drain rate (8% per hour)
"""

# Sample run:
# has_enough_battery(100, 5) → True
# has_enough_battery(50, 8) → False

# --- YOUR CODE GOES HERE ---

# Function to check if battery will last
def has_enough_battery(current_percent, hours_needed):
    drain_needed = hours_needed * 8  
    return current_percent >= drain_needed

def time_remaining(current_percent):
    return current_percent / 8

# --- Test cases ---
print(has_enough_battery(100, 5))  # True
print(has_enough_battery(50, 8))   # False

print(time_remaining(80))           # 10.0 hours
print(time_remaining(64))           # 8.0 hours

    


