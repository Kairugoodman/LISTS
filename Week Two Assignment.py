#create empty list
my_list =[]

#append my list
for item in [10, 20, 30, 40]:
    my_list.append(item)
    print(my_list)

#Insert the value 15 at the second position in the list.
my_list.insert(1, 15)
print("updated my_list;", my_list)

#Extend my_list
my_list.extend([50, 60, 70])
print("extended my_list:", my_list)

#Remove the last element from my_list.
my_list.pop()
print("List with removed item:", my_list)

#sort list in ascending order
my_list.sort()
print('list in ascending order:',my_list)

#Find and print the index of the value 30 in my_list

index_30 = my_list.index(30)
print("index_30:", index_30)



