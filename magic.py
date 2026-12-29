
import random
import time

print("================================")
print("       🔥 NUMBER MAGIC 🔥")
print("================================")

name = input("Enter your name: ")

print(f"\nWelcome {name}! Let's test your luck...")

time.sleep(1)

number = random.randint(1, 100)

if number >= 90:
    result = "LEGENDARY! You are a genius 🏆"
elif number >= 70:
    result = "SUPERSTAR! Amazing luck ⭐"
elif number >= 40:
    result = "COOL! You have good vibes 😎"
else:
    result = "CHAOS MODE! Try again 😂"

print("\nYour lucky number is:", number)
print("Your result:", result)

print("\nThanks for playing! 🚀")