# assignment 2 creative task
# Name: Sandra Chang
# Collaborators:


# Create something interactive using loops and/or functions:
# a pattern generator, animation sequence, ASCII game, rhythm visualizer,
# interactive poem, countdown timer, or text-based art maker.
#
# You may use while loops, for loops, and functions to create dynamic behavior.
#
# Minimum Requirements (Undergrads)
# Must use at least one loop (for or while).
# Use at least two of: input, if/elif/else, functions, string manipulation, or range().
# Produce dynamic output that changes based on user input or loop iteration.
# Include a brief header comment with a 1-sentence concept description.
#
# Graduate Extension (Grads must also include)
# Add at least one custom function with parameters that affects the output.
# Use both a for loop AND a while loop (or demonstrate a break statement with control flow).
# Create meaningful variation: the output should substantially change based on different inputs or conditions.


# Creative Example 1 (Simple Pattern):

# size = int(input("Pattern size: "))
# for i in range(1, size + 1):
#     print("✨" * i)


# Creative Example 2 (Function-based):

# def countdown(n):
#     """Countdown from n to 1 with visual flair"""
#     for i in range(n, 0, -1):
#         print("⏰ " + str(i) + " " + "⭐" * i)
#     print("🎉 TIME'S UP!")
#
# seconds = int(input("Countdown from: "))
# countdown(seconds)


# Creative Example 3 (Interactive Loop):

# emoji = input("Choose an emoji: ")
# action = input("Type 'add' to grow or 'stop' to quit: ")
# count = 1
#
# while action == "add":
#     print(emoji * count)
#     count += 1
#     if count > 10:
#         print("Maximum size reached!")
#         break
#     action = input("Type 'add' to grow or 'stop' to quit: ")


# --- YOUR CODE GOES BELOW ---
"""
An interactive text-based chat with Albert Camus, focusing on absurdism and existentialism.
"""

import random

# Responses and follow-ups
responses = {
    "life": ("Life is full of absurdities. Do you feel it has meaning? (yes/no)", "follow_life"),
    "death": ("Death is certain, yet life persists. How do you feel about mortality? (sad/happy/neutral)", "follow_death"),
    "absurd": ("The absurd emerges when we demand meaning from the meaningless. Do you confront it daily? (yes/no)", "follow_absurd"),
    "freedom": ("Revolt is the conscious exercise of freedom. Do you embrace your freedom? (yes/no)", "follow_freedom"),
    "existence": ("Existence precedes essence. How do you feel about your existence? (sad/happy/neutral)", "follow_existence"),
    "meaning": ("Meaning is what we create in the face of the absurd. Do you seek meaning actively? (yes/no)", "follow_meaning")
}

# Follow-up handling
follow_ups = {
    "follow_life": {
        "yes": "Ah, then you are creating your own essence through action.",
        "no": "That is the very essence of the absurd: life without ultimate meaning."
    },
    "follow_death": {
        "sad": "Sorrow is natural, but confronting mortality gives life depth.",
        "happy": "Joy in life even knowing death is courageous.",
        "neutral": "Acceptance of mortality is a mark of wisdom."
    },
    "follow_absurd": {
        "yes": "Courage! Facing the absurd daily is the path to freedom.",
        "no": "Many flee, yet to live authentically is to confront it."
    },
    "follow_freedom": {
        "yes": "Excellent. Freedom is both a gift and responsibility.",
        "no": "Avoiding freedom is common, yet awareness brings liberation."
    },
    "follow_existence": {
        "sad": "Even in sadness, existence challenges us to find meaning.",
        "happy": "Happiness shows you embrace existence fully.",
        "neutral": "Neutral reflection is still reflection, which is important."
    },
    "follow_meaning": {
        "yes": "Then you are creating your own essence through action.",
        "no": "Perhaps you are observing, which is the first step to revolt."
    }
}


def camus_response(user_input, current_follow=None):
    user_input = user_input.lower().strip()
    
    # Handle follow-up answers
    if current_follow:
        if user_input in follow_ups[current_follow]:
            return follow_ups[current_follow][user_input], None
        elif user_input in ["yes", "y"] and "yes" in follow_ups[current_follow]:
            return follow_ups[current_follow]["yes"], None
        elif user_input in ["no", "n"] and "no" in follow_ups[current_follow]:
            return follow_ups[current_follow]["no"], None
        else:
            return "Please respond with the guided options.", current_follow
    
    # Detect keywords in user input
    for keyword in responses:
        if keyword in user_input:
            reply, follow = responses[keyword]
            return reply, follow
    
    # Default response for anything else
    return "Try focusing on themes like 'life', 'death', 'absurd', 'freedom', 'existence', or 'meaning'.", None

# Guided chat loop
def guided_camus_chat():
    print("Welcome! You are now talking to Albert Camus. Type 'quit' to exit.")
    
    # choose tone
    while True:
        tone = input("Choose a philosophical tone ('absurd' or 'existential'): ").strip().lower()
        if tone in ["absurd", "existential"]:
            print(f"Camus: Excellent. We will speak in a {tone} tone.\n")
            break
        else:
            print("Camus: Please choose either 'absurd' or 'existential'.")
    
    # Initial prompt
    print("Camus: Let's discuss some concepts. Type themes like 'life', 'death', 'absurd', 'freedom', 'existence', or 'meaning'.")
    
    current_follow = None
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            print("Camus: Until next time, remember to confront the absurd.")
            break
        
        response, current_follow = camus_response(user_input, current_follow)
        print(f"Camus: {response}")

# Start the guided chat
guided_camus_chat()









