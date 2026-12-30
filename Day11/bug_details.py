from dataclasses import dataclass
@dataclass

class Bug:
   bug_id:int
   summary:str
   severity:str

bug=Bug(100,"login button not working","High")
print(bug)