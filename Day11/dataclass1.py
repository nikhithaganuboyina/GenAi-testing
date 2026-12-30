from dataclasses import dataclass

@dataclass
class TestCase:
    test_id: int
    test_title: str
    expected: str
    actual: str
    status: str

test_case = [
    TestCase(101, "verify login", "success", "success", "pass"),
    TestCase(102, "verify login button", "Success", "not working", "fail")
]

for test in test_case:
    print(test)