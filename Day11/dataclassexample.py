class Bug:
    def __init__(self,bug_id,summary,severity):
        self.bug_id=bug_id
        self.summary=summary
        self.severity=severity

bug=Bug(100,"login button not working","High")
print(bug.bug_id)
print(bug.summary)




