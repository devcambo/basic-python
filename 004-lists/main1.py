sampleList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# print list
print(sampleList)
print(sampleList[0]) # first item
print(sampleList[-1]) # last item
print(sampleList[-2]) # second last item
print(sampleList[1:5]) # range of index
print(1 in sampleList) # is the list has number 1
print(100 not in sampleList) # is the list doesn't have number 100
print('-----------------------------')

sampleList2 = ['apple', 'book', 'car', 'door']

# change by using index
# sampleList2[0] = 'Apple'

# change by using range
# newLs = ['khmer', 'thai', 'lao']
# sampleList2[0:3] = newLs

# insert method with a specific index
# sampleList2.insert(0, 'ABC')

# append method is use to add a new item to a list
# insert & append is that insert need specific index to assign a new item but for append it will add the item to the end of the list
sampleList2.append('eye')

# extend the list
# imagine that we have 2 lists and we want to combine it together this is where the extend come in picture
aLs = [1,2,3]
bls = [3,4,5]
aLs.extend(bls)
# print(aLs)

# remove the item from a list
sampleLsforremove = [1,2,3]
sampleLsforremove.remove(2) # remove with item not index

# remove with specific index we use pop
thislist = ["apple", "banana", "cherry"]
thislist.pop(1) # item at index 1 which is banna will be remove from the list, when we use pop without the specific index last item in the list will be remove
print(thislist)

# clear the list
thislist.clear()

print(sampleList2)
print(thislist)