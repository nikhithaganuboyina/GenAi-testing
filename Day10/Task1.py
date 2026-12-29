"""test login API
Rules:
  1.username cannot be empty
  2.password cannot be empty
  3.username must be admin
  4.password must be admin@123

test case desgin:
TC001 | admin|admin123| Login successful
TC002| empty|admin2123|username cannot be empty
TC003 |admin|empty|passwaord cannot be empty
"""
class EmptyUsername(Exception):
    pass
class EmptyPassword(Exception):
    pass
class InvalidUsername(Exception):
    pass
class InvalidPassword(Exception):
    pass

def test_login(username,password):
    try:
        if username==" ":
            raise EmptyUsername("username cannot be empty")
        if password==" ":
            raise EmptyPassword("passwaord cannot be empty")
        if username!="admin":
            raise InvalidUsername("username is not valid")
        if password!="admin@123":
            raise InvalidPassword("password is not valid")
        print("login successfully")

    except (EmptyUsername,EmptyPassword,
            InvalidUsername,InvalidPassword) as e:
        print(e)

print("TC001")
test_login("admin", "admin@123")

print("TC002")
test_login("", "admin@123")

print("TC003")
test_login("admin", "")

print("TC004")
test_login("user", "admin@123")

print("TC005")
test_login("admin", "wrong123")
        