"""activity1:create a class:
    1.chatbot(c):response(),report()
    2.rag(c):response(),report()
    3.Agent(c):response(),report()
    4.BaseTest(P)

Attributes:
test id:int
test name:str
test execution:str->run or not Run 
test status: fail or pass"""



class BaseTest:
    def __init__(self,test_id,test_name,test_execution,test_status):
        self.test_id=test_id
        self.test_name=test_name
        self.test_execution=test_execution
        self.test_status=test_status

class Chatbot(BaseTest):
    def response(self):
        print("Chatbot response generated")

    def report(self):
        print("Chatbot Test Report")
        print("Test ID:",self.test_id)
        print("Test Name:",self.test_name)
        print("Test Execution:",self.test_execution)
        print("Test Status:",self.test_status)

class RAG(BaseTest):
    def response(self):
        print("RAG response generated")

    def report(self):
        print("RAG Test Report")
        print("Test ID:",self.test_id)
        print("Test Name:",self.test_name)
        print("Test Execution:",self.test_execution)
        print("Test Status:",self.test_status)

class Agent(BaseTest):
    def response(self):
        print("Agent response generated")

    def report(self):
        print("Agent Test Report")
        print("Test ID:", self.test_id)
        print("Test Name:", self.test_name)
        print("Test Execution:", self.test_execution)
        print("Test Status:", self.test_status)

c=Chatbot(101, "Chatbot Testing", "run", "pass")
r=RAG(102, "RAG Testing", "run", "pass")
a=Agent(103, "Agent Testing", "not Run", "fail")

c.response()
c.report()


r.response()
r.report()


a.response()
a.report()



