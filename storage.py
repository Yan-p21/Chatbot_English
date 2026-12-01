import json

# save infos
def save_user(user):
    with open("data/user.json", "w", encoding="utf-8") as file:
        json.dump(user, file, indent=4, ensure_ascii=False)
        
# load infos
def load_user():
    try:
        with open("data/user.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return None
