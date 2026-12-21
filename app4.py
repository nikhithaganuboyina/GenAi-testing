test_cases={
    "TC_Id":"Tc_001",
    "Title":"verify that search bar is visible",
    "Requirements":"Req_01",
    "preconditions":"product details page is opened",
    "expected result":"search bar is visible"
}
for key in test_cases:
    print(key,":",test_cases.get(key))

test_cases["status"]="pass"
print(test_cases)


age=int(input("enter age:"))
if age<18:
    print("below")
elif age>18 and age<=60:
    print("valid")
else:
    print("above")



test_cases_list = [
    {
        "TC_Id": "TC_001",
        "Title": "Verify that search bar is visible",
        "Requirements": "Req_01",
        "preconditions": "Product details page is opened",
        "expected result": "Search bar is visible",
        "priority": 1
    },
    {
        "TC_Id": "TC_002",
        "Title": "Verify that login button is visible",
        "Requirements": "Req_02",
        "preconditions": "Login page is opened",
        "expected result": "Login button is visible",
        "priority": 2
    },
    {
        "TC_Id": "TC_003",
        "Title": "Verify that search functionality works",
        "Requirements": "Req_01",
        "preconditions": "Product details page is opened",
        "expected result": "Relevant products are displayed",
        "priority": 1
    }
]

for tc in test_cases_list:
    if tc["priority"] == 1:
        print(tc["TC_Id"])
