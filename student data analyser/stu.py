
stu_records={

}
results={}
n=int(input("how many students :"))
m=int(input("how many subjects :"))
for i in range(n):
    name=input("enter name of student:")
    marks=[]
    for j in range(m):
       marks.append(int(input("enter marks of student:" )))
    stu_records[name]=marks
print(stu_records)
for na,mk in stu_records.items():
   if any(mark<40 for mark in mk):
       print(f"{na} is failed")
   else:
     print("passed students data ->")
     total=sum(mk)
     avg=total/len(mk)
     if avg>=90:
           grade= "GRADE A"
     elif avg>=75:
            grade="GRADE B"
     elif avg>=60:
            grade="GRADE C"
     else:
            grade="GRADE D"

     results[na]={
      "total":total, "average":avg , "G2rade":grade
   }

print(results)

top_scorer=""
top_score=0
for na,data in results.items():
     if top_score<data["total"]:
         top_score=data["total"]
         top_scorer=na
         top_avg=data["average"]
print(f"top scorer is {top_scorer} with score {top_score} with average {top_avg}")