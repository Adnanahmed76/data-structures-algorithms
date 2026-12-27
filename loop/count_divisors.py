# count divisors using a for loop
num=int(input("Enter the number to find count of divisors: "))
result=0
for i in range(1,num+1):
    if num%i==0:
        result=result+1
print("count of divisors is ",result)