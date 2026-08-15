def create_user():
    name = input("What is your name? ")
    age = ask_age()
    level = ask_level()

    user = {
        "name": name,
        "age": age,
        "level": level,
        "score": 0,
        "learned_words": []
    }

    return user

def ask_age():
    while True:
        try:
            age = int(input("How old are you? "))
            if age <= 0:
                print("Age must be greater than 0.")
            else:
                return age
        except ValueError:
            print("Please enter a valid number.")

def ask_level():
    valid_levels = ["A1", "A2", "B1", "B2", "C1", "C2"]
    while True:
        level = input("What is your level? ").upper()
        if level in valid_levels:
            return level
        print("Invalid level, try again.")

def show_level_message(user):
    level = user["level"]

    if level == "A1":
        print("You are a beginner.")
    elif level == "A2":
        print("You have the basics.")
    elif level == "B1":
        print("You are an intermediate learner.")
    elif level == "B2":
        print("You are an upper-intermediate learner.")
    elif level == "C1":
        print("You are an advanced learner.")
    elif level == "C2":
        print("You are a proficient English speaker.")
    else:
        print("Level not recognized.")
