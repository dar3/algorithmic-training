def solution(N):
    binaryNumber = bin(N)
    # deletes 2 first signs
    binaryNumberClear = binaryNumber[2:]
    # clear zeros at the end
    # binaryNumberClearest = binaryNumberClear.rstrip('0')

    # print("Binary number before clearing 0 on the end", str(binaryNumberClear))
    # print('Without 0 at the end:', str(binaryNumberClearest))

    maxGap = 0
    currentGap = 0
    for i in binaryNumberClear:
        if i == '0':
            currentGap += 1
        elif i == '1':
            if currentGap > maxGap:
                maxGap = currentGap

            currentGap = 0
# print(str(binaryNumber))
#     return binaryNumberClear
    print("Result of calling", N, "is", maxGap)
    return maxGap


solution(1041)
solution(32)