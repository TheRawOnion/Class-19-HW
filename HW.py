OrigList = [5, 8, 6, 3, 7, 8, 2, 9]
sqrList = [number * number for number in OrigList]
OddList = []
EvenList = []
for number in sqrList:
    if number % 2 == 0:
        EvenList.append(number)
    else:
        OddList.append(number)
print("The original list is,", OrigList)
print("The numbers in the original list squared are,", sqrList)
print("The odd numbers in the squared list are,", OddList)
print("The even numbers in the squared list are,", EvenList)