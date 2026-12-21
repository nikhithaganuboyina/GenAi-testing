tc={"id":"TC-LOGIN-02",
    "expected":"Incorrect Password",
    "priority":1}
print(tc["id"])
tc["status"]="Pass"
print(tc.keys())
print(tc.get("owner","unassigned"))
print(tc.keys())