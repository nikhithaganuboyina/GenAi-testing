a="cart total wrong"
print(a)
print(a.upper())
y="BUG-2026-0457"
b=y.split("-")
print("year",b[1])
print("number",b[2])

result=["pass","pass","fail","pass","fail","pass"]
c=result.count("pass")
print("no of pass",c)
print("pass percentage" ,c/6*100)

answer="Fees are due on 10 january"
ans=("10 january" in answer)
if ans==True:
    print("Pass")
else:
    print("Fail")

q="REQ-03,REQ-04,REQ-05"
ids=q.split(",")
for id,i in enumerate(ids,1):
    print(i,":",id)
