
# reverse the number
def reverse_number(n):
    reverse=0
    while n > 0:
        digit=n%10
        reverse=reverse*10+digit
        n//=10
    return reverse
num=int(input("Enter the number"))
result=reverse_number(num)
print(f"Reverse the number{result}")