#check digits
n=int(input("Please Enter the number"))
count=0
while n>0:
    if n==0:
        print("1")
    digit=n%10
    count=count+1
    n//=10
print(count)
    