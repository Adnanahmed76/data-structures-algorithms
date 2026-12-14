from  array import *

val= array('i',[2,3,4,5,6,7,8,10,123,9])

#val= array('u',["a","b","c","d","e"])
for i in range(0,len(val)):
    print(val[i],end="")

print('\n')
for x in val:
    print(x)

print('\n')

print(val.typecode)



#reverse the array
val.reverse()

for i in range(0,len(val)):
    print(val[i],end="")