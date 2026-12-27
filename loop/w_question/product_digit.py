# product of digits

def product_digt(n):
    product=1
    while n > 0:
        lastdigit=n%10
        product=product*lastdigit
        n//=10
    return product


n=int(input("Enter the number"))

result=product_digt(n)
print(result)
