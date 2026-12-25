from numpy import *
#one dimensional array

#val=linspace(10,30,10)
#val = arange(10,20,2)
val= logspace(10,20,2)

val =full(10,5)

for x in val:

    print(x,end=" ")


# two dimensional array
zero=array(10)

print(zero)

one=array([1,2,3,4,5])

print(one)

two =array([[1,2,3],[4,5,6],[7,8,9]])# three dimensional array

print(two)

three =array([[[1,2],[3,4]],[[5,6],[7,8]]])

print(three)