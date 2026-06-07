myList = [2,5, 6,7,8,9]


# squareList =[]
# for list in myList:
#     squareList.append(list*2)
## instead of this we can write
squareList =[i**2 for i in myList]

print(squareList)