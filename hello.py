"""A tiny script that brightens your day with a random greeting."""

import random

GREETINGS = [
    "Hello, world! 🌍",
    "Have a wonderful day! ☀️",
    "You're doing great! 🚀",
    "Keep building awesome things! 🔧",
    "Stay curious, stay kind. 💡",
]

if __name__ == "__main__":
    print(random.choice(GREETINGS))
