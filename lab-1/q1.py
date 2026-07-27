def findlargest(a,b,c):
    if a > b and a > c:
        return a
    if b > c and b > a:
        return b
    return c

print(findlargest(5,7,3))
