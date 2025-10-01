guests = ["ramy", "taha", "sameh", "janna"]
names = input("Please enter your name:\n").strip().lower()
if names in guests:
  print(f"Good to see you, {names.capitalize()} \nwelcome to the party")
else:
  print(f"Sorry, couldn't find the name {names.capitalize()} on our list")
