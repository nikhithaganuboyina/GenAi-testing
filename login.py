tc=[
    {
        "id":"admin",
        "password":"admin123"
    },
     {
        "id":"sravs",
        "password":"admin123"
    },
    {
        "id":"admin",
        "password":"pooji123"
    },
    {+
        "id":"nikki",
        "password":"nikki123"
    }
]
for d in tc:
    if d["id"]=="admin" and d["password"]=="admin123":
       print("pass")
    else:
        print("fail")