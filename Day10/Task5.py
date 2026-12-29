class ChatTest:
    def __init__(self,test_id,question,expected_keyword,actual_answer):
        self.test_id=test_id
        self.question=question
        self.expected_keyword=expected_keyword
        self.actual_answer=actual_answer
    def run(self):
        if self.expected_keyword.lower() in self.actual_answer.lower():
            return "PASS"
        else:
            return "FAIL"
    def report(self):
        return f"{self.test_id}|{self.run()}"
gt1 = ChatTest("GT01", "What is Python?", "programming", "Python is a programming language")
gt2 = ChatTest("GT02", "What is RAG?", "retrieval", "RAG uses document search")
gt3 = ChatTest("GT03", "What is Java?", "object-oriented", "Java is an object-oriented language")
gt4 = ChatTest("GT04", "What is AI?", "intelligence", "AI simulates human intelligence")
gt5 = ChatTest("GT05", "What is SQL?", "database", "SQL is used for database operations")

t=[gt1,gt2,gt3,gt4,gt5]
pass_count=0
fail_count=0

for test in t:
    result=test.run()
    print(test.report())
    if result=="PASS":
       pass_count+=1
    else:
        fail_count=+1

print("\nTotal:",len(t))
print("PASS:", pass_count)
print("FAIL:", fail_count)