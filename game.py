# game.py — A simple color guessing game 🎨
# Run with: python3 game.py

import random

# ANSI color codes for fun colors
colors = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "purple": "\033[95m",
    "cyan": "\033[96m",
    "end": "\033[0m"
}
print(colors["cyan"] + "🎮 Welcome to the Color Guess Game!" + colors["end"])

# Pick a random color
color_list = list(colors.keys())[:-1]  # all except "end"
secret_color = random.choice(color_list)

# Let the player guess 3 times
for turn in range(3):
    guess = input(f"Turn {turn+1}/3 - Guess the color: ").lower()
    if guess == secret_color:
        print(colors["green"] + "✅ You guessed it! Great job!" + colors["end"])
        break
    else:
        print(colors["red"] + "❌ Nope! Try again." + colors["end"])
else:
    print(colors["yellow"] + f"😅 The color was {secret_color}." + colors["end"])

print(colors["purple"] + "Thanks for playing!" + colors["end"])

# game.py — Color Guess Game 🎨 + Score Tracker 🏆
# Run with: python3 game.py

import random
import os

# 🎨 Color codes
colors = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "purple": "\033[95m",
    "cyan": "\033[96m",
    "end": "\033[0m"
}

score_file = "score.txt"

# 🧾 Load previous score if it exists
if os.path.exists(score_file):
    with open(score_file, "r") as f:
        score = int(f.read().strip() or 0)
else:
    score = 0

print(colors["cyan"] + "🎮 Welcome to the Color Guess Game!" + colors["end"])
print(colors["yellow"] + f"Your current score: {score}" + colors["end"])

# 🎲 Pick a random color
color_list = list(colors.keys())[:-1]
secret_color = random.choice(color_list)

# 💡 Let the player guess 3 times
for turn in range(3):
    guess = input(f"Turn {turn+1}/3 - Guess the color: ").lower()
    if guess == secret_color:
        print(colors["green"] + "✅ You guessed it! Great job!" + colors["end"])
        score += 1
        break
    else:
        print(colors["red"] + "❌ Nope! Try again." + colors["end"])
else:
    print(colors["yellow"] + f"😅 The color was {secret_color}." + colors["end"])
    score -= 1

# 💾 Save new score
with open(score_file, "w") as f:
    f.write(str(score))

print(colors["purple"] + f"🏆 Your new score: {score}" + colors["end"])
print(colors["cyan"] + "Thanks for playing!" + colors["end"])# game.py — Color Guess Game 🎨 + Scoreboard 🏆
# Run with: python3 game.py

import random
import os
from datetime import datetime

# 🎨 Terminal colors
colors = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "purple": "\033[95m",
    "cyan": "\033[96m",
    "end": "\033[0m"
}

score_file = "scoreboard.txt"

# 🧾 Load scoreboard
def load_scoreboard():
    if not os.path.exists(score_file):
        return []
    with open(score_file, "r") as f:
        lines = f.readlines()
        return [line.strip() for line in lines]

# 💾 Save a new entry
def save_score(name, score):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(score_file, "a") as f:
        f.write(f"{name} | {score} | {time_now}\n")

# 🏆 Get highest score
def get_high_score(entries):
    high = 0
    best = "None"
    for e in entries:
        try:
            parts = e.split(" | ")
            s = int(parts[1])
            if s > high:
                high = s
                best = parts[0]
        except:
            pass
    return high, best

# 🚀 Start game
print(colors["cyan"] + "🎮 Welcome to the Color Guess Game!" + colors["end"])
name = input("Enter your name: ")

entries = load_scoreboard()
high_score, best_player = get_high_score(entries)
print(colors["yellow"] + f"🏆 Highest Score: {high_score} by {best_player}" + colors["end"])

score = 0
color_list = list(colors.keys())[:-1]
secret_color = random.choice(color_list)

# 🎯 The guessing game
for turn in range(3):
    guess = input(f"Turn {turn+1}/3 - Guess the color: ").lower()
    if guess == secret_color:
        print(colors["green"] + "✅ Correct!" + colors["end"])
        score += 1
        break
    else:
        print(colors["red"] + "❌ Wrong! Try again." + colors["end"])
else:
    print(colors["yellow"] + f"😅 The color was {secret_color}." + colors["end"])

# 💾 Save result
save_score(name, score)

print(colors["purple"] + f"🏁 Game Over! {name}, your score: {score}" + colors["end"])
print(colors["cyan"] + "Thanks for playing!" + colors["end"])
