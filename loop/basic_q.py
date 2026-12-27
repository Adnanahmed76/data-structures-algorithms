#generate roll numbers

student = int(input("Enter the number of students"))
for i in range(101, 101+student):
    print("Roll number of student is ", i)


#multiplication table

num=int(input("Enter the number to print multiplication table: "))
for i in range(1,11):
    result=i*num
    print(f"{num}*{i}={result}")