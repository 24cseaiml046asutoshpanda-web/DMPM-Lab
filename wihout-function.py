def calculateMean():
    inputList = list(eval(input("Enter the data points: ")))
    
    total = 0
    for i in inputList:
        total += i
    
    return total / len(inputList)
    
    
def claculateMedian():
    inputList = list(eval(input("Enter the data points: ")))
    
    inputList.sort()
    n = len(inputList)
    
    if(n % 2 == 0):
        return (inputList[int(n/2)] + inputList[int(n/2) + 1]) / 2
    else:
        return inputList[int(n/2)]

def calculateMode():
    inputList = list(eval(input("Enter the data points: ")))
    count = {}
    for i in inputList:
        count[i] = count.get(i, 0) + 1
        
    maxFrq = 0 
    val = 0
    for key, value in count.items():
        if(maxFrq <= value):
            maxFrq = value
            val = key
    return val

def calculateVarience():
    inputList = list(eval(input("Enter the data points: ")))
    
    total = 0
    for i in inputList:
        total += i
    
    meanVal = total / len(inputList)
    
    total = 0
    for i in inputList:
        total += (i - meanVal) ** 2
        
    return  total / len(inputList)

def calculateStdD():
    inputList = list(eval(input("Enter the data points: ")))
    
    total = 0
    for i in inputList:
        total += i
    
    meanVal = total / len(inputList)
    
    total = 0
    for i in inputList:
        total += (i - meanVal) ** 2
        
    return  (total / len(inputList)) ** 0.5

print(calculateStdD())