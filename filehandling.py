#import req modules
import json

#Create data
test_cases={
    "id":"Tc_001",
    "title":"verify login success",
    "preconditions":"chrome browser",
    "steps":"open-click-insert-check",
    "expected":"login Success"
}

#store data in JSON file
with open("test.json","w") as f:
    json.dump(test_cases,f,indent="")

print("Data saved!")


#load the data from the file
with open("test.json","r") as f:
    loaded_data=json.load(f)

#display all the data
print("Id: ",loaded_data["id"]);
print("title: ",loaded_data["title"]);







# Create multiple test cases
test_cases1 = [
    {
        "id": "TC_001",
        "title": "Verify login success",
        "preconditions": "Chrome browser",
        "steps": "Open-click-insert-check",
        "expected": "Login Success"
    },
    {
        "id": "TC_002",
        "title": "Verify login with invalid password",
        "preconditions": "User is registered",
        "steps": "Open-enter username-enter wrong password-click login",
        "expected": "Error message displayed"
    },
    {
        "id": "TC_003",
        "title": "Verify login with empty fields",
        "preconditions": "Login page is open",
        "steps": "Leave username and password empty-click login",
        "expected": "Validation message displayed"
    }
]

# Store data in JSON file
with open("test.json", "w") as f:
    json.dump(test_cases1, f, indent=4)

print("Data saved!")

# Load data from JSON file
with open("test.json", "r") as f:
    loaded_data = json.load(f)

# Display all test cases
for test in loaded_data:
    print("ID:", test["id"])
    print("Title:", test["title"])
    print("Preconditions:", test["preconditions"])
    print("Steps:", test["steps"])
    print("Expected:", test["expected"])
   
