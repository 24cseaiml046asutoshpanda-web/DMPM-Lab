def checkPalindrom(inputStr):
    reversedString = inputStr[::-1]
    
    if(inputStr == reversedString):
        return "Palindrom"
    return "Not Palindrom"

print(checkPalindrom("moom"))