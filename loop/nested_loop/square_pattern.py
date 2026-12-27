# solid square pattern
 
num=int(input("enter the number"))
rows=[]

for i in range(1,num+1):
    row=""

    for j in range(1,num+1):
        row=row+"*"

    rows.append(row)
print("\n".join(rows))