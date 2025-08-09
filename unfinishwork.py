def numofbits(n):
    count = 0
    while(n):
        count+=1
        n >>= 1
    return count
num = int(input("Write a number here: "))
print("Bit number: ", numofbits(num))