from array import *

#val= array("i",[1,2,3,4,5,6,7,8,9,])
#abc=val[2:5] #starting index is 2 and ending index is 5 it will print only from index 2 to 4
#for i in range(0,len(abc)):
  #  print(abc[i],end=" ")


arr=array('i',[])
n = int(input("Enter the size of array: "))
for i in range(n):
    x=input("Enter the next value: ")
    arr.append(int(x))
for x in arr:
    print(x,end=" ")

    