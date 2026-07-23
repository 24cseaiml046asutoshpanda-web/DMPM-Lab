def sumOfDigits(number):
    num = str(number)
    
    num = list(num)
    num = "+".join(num)
        
    return eval(num)
    
print(sumOfDigits(252))