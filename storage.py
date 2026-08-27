import json

# save infos
def save_user(user):
    with open("data/user.json", "w") as file:
        json.dump(user, file, indent=4)
        
# load infos
def load_user():
    try:
        with open("data/user.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return None
