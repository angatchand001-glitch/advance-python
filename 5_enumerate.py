l = [3, 454,23,23,"an"]

# index= 0
# for item in l:
#     print(f"the item number index at {index} is {item}")
#     index+=1

## this can be simplified using enumerate

for index, item in enumerate(l):
    print(f" index {index} is {item}")