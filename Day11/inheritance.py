class Tester:
    def __init__(self,tester_id,tester_name):
        self.tester_id=tester_id
        self.tester_name=tester_name

    def login(self):
        print("login")
    def run(slef):
        print("from parent")

class manualTester(Tester):
    def execute_manual_test(self):
        print("manual testing")
    def run(slef):
            print("from chiled1")

class AutomationTester(Tester):
    def execute_automation_tester(self):
        print("Automation testing")
    def run(slef):
            print("from child2")

a=manualTester(101,"Nikki")
b=AutomationTester(102,"Sravs")

a.login()
a.execute_manual_test()
a.run()

b.login()
b.execute_automation_tester()
a.run()