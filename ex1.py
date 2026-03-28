def Even(num):
    return num%2==0
print(list(filter(Even, range(1,11))))