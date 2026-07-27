def countVowel(inputString):
    count = 0
    vowels = "aeiouAEIOU"
    for i in inputString:
        if vowels.find(i):
            count +=1
            
    return count

print(countVowel("ahfa"))
        