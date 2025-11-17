# assignment 2 - Task 2
# Name: sandra chang
# Collaborators:


# ---------- Task 2: TikTok Scrolling Tracker ----------

# Scenario:
#     1. You're monitoring your TikTok usage to avoid doomscrolling.
#     2. You want to track how many videos you watch before deciding to close the app.
#     3. After watching 10 videos, you MUST take a break.

# What your program should do:
#     1. Start with 0 videos watched.
#     2. Repeatedly ask: "scroll or close? "
#     3. If user types "scroll", increment the counter and print "📱 video X watched"
#     4. If user types "close", print "Good job! You watched X videos" and stop.
#     5. If counter reaches 10, print "Time limit reached! Touch grass 🌱" and stop automatically.
"""
    6. MUSIC TECH MFA EXTENSION: (Optional for BFA)
       Track "minutes spent" assuming each video is 1.5 minutes.
       Print total minutes when done.

       HINT: Multiply videos watched by 1.5
"""

# Rules / constraints:
#     • Use a while loop
#     • Use a counter variable
#     • Use break to stop the loop
#     • Handle both user choice and automatic limit

# Sample run 1 (user closes early):
# scroll or close? scroll
# 📱 video 1 watched
# scroll or close? scroll
# 📱 video 2 watched
# scroll or close? close
# Good job! You watched 2 videos

# Sample run 2 (hits limit):
# scroll or close? scroll
# 📱 video 1 watched
# [... continues until 10 ...]
# 📱 video 10 watched
# Time limit reached! Touch grass 🌱

videos_watched = 0

# --- YOUR CODE GOES HERE ---
videos_watched = 0
video_limit = 10
video_length = 1.5  # minutes per video

while True:
    choice = input("scroll or close? ").strip().lower()
    
    if choice == "scroll":
        videos_watched += 1
        print(f"📱 video {videos_watched} watched")
        
        if videos_watched >= video_limit:
            print("Time limit reached! Touch grass 🌱")
            break
    elif choice == "close":
        print(f"Good job! You watched {videos_watched} videos")
        total_minutes = videos_watched * video_length
        print(f"Total time spent: {total_minutes:.1f} minutes")
        break
    else:
        print("Please type 'scroll' or 'close'.")
