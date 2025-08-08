#Creating an empty list in python called my_list
my_list=[]
#Appending/Adding items to a list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print("After append:", my_list)

#Inserting the value 15 at the second position in the list

my_list[1]=15

print("After inserting 15:", my_list)

#Extend my_list with another list: [50, 60, 70].

another_list=[50,60,70]

my_list.extend(another_list)

print("After extending:", my_list)

#Removing the last element from my_list.

del my_list[-1]

print("After deleting last item:", my_list)

#Sort my_list in ascending order.

my_list.sort()

print("After sorting in ascending:", my_list)

#Find and print the index of the value 30 in my_list.

my_list.index(30)

print("the index of 30:", my_list.index(30))

