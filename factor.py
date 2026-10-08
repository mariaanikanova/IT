#!/usr/bin/python3
def mn(n):
    for div in range(2,int(n**0.5)+1):
        if n % div == 0:
            return mn(div) + mn(n//div)
    return [n]

a = int(input('введите число '))
print(mn(a))
