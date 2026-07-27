def facorial(number):
    if(number == 1):
        return number
    return number * facorial(number-1)
print(facorial(3))