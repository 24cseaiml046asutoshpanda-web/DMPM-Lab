import numpy as np
from scipy import stats

def claculateMean():
  inputVal = np.array(eval(input("Enter the values: ")))
  return inputVal.mean()

def calulateMedian():
  inputVal = np.array(eval(input("Enter the values: ")))
  return np.median(inputVal)

def claculateMode():
  inputVal = np.array(eval(input("Enter the values: ")))
  return stats.mode(inputVal)
claculateMode()

def calculateVarience():
    inputVal = np.array(eval(input("Enter the values: ")))
    return np.var(inputVal)
    
    
def calculateStdD():
    inputVal = np.array(eval(input("Enter the values: ")))
    return np.var(inputVal) ** 0.5