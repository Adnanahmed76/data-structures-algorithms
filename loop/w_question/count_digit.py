#count the digits


def count_digit_while(n):
    if n==0:
        return 1
    result=0

    while n>0:
        digit=n%10
        result=result+digit
        n//=10

    return result

n=int(input("Enter the number"))
answer=count_digit_while(n)
print(answer)

