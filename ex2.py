def Prime(num):
    if num > 1:
        for val in range(2, int(num**0.5) + 1):
            if (num % val) == 0:
                return False
        return 1
print(list(filter(Prime, range(1, 21))))