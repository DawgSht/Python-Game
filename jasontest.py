import json

# Step 1: Create a Python dictionary
user_data = {
    "name": "Alice",
    "age": 30,
    "email": "alice@example.com",
    "is_admin": False,
    "hobbies": ["reading", "gaming", "cycling"]
}

# Step 2: Save dictionary to a JSON file
with open("SaveData/user_data.json", "w") as file:
    json.dump(user_data, file, indent=4)  # 'indent=4' makes it pretty

print("Data saved to user_data.json!")

# Step 3: Load the JSON data back from the file
with open("SaveData/user_data.json", "r") as file:
    loaded_data = json.load(file)

# Step 4: Use the loaded data
print("Data loaded from JSON:")
print(loaded_data["name"])
print(loaded_data)