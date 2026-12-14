from  array import *

val= array('i',[2,3,4,5,6,7,8,10,123,9])

#val= array('u',["a","b","c","d","e"])
val.insert(8,17)
copyArray= array(val.typecode,(x*2 for x in val)) # iterating element in variable x
copyArray.pop(5)
copyArray.remove(10)
for i in range(0,len(copyArray)):
    print(copyArray[i],end=" ")
val.append(120)

print("\n")
for i in range(0,len(val)):
    print(val[i],end=" ")
