#buying a laptop from our saving amount
target=int(input("Enter your targer"))
monthly_s=int(input("enter your monthly saving"))
balance=0
months=0
while balance<target:
    balance=balance+monthly_s
    months=months+1

print("Total months",months)
print("total saving",balance)
