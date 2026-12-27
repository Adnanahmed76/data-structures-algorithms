# sum of natural numbers using a for loop

num=int(input("Enter the number to find sum of natural numbers: "))
count=0
for i in range(1,num+1):
    count=count+i

print("sum of natural numbers is ",count)

#sum of even numbers using a for loop
numm=int(input("Enter the number to find sum of even numbers: "))
countt=0
for i in range(1,numm+1):
    if i%2==0:
        countt=countt+i
print("sum of even numbers is ",countt)
