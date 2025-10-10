### This is all I have learnt about the list ###
List = ['apple','banana','cherry',1,2,3,True,False]
print(List)
print(type(List))

list_len = len(List)

# List items are ordered, changeable, and allow duplicate values.
# List items are indexed, the first item has index [0], the second item has index [1] etc.

for i in range(len(List)):
    print(List[i])
    
for i in (List):
    print(i)

# Negative indexing means start from the end
# -1 refers to the last item, -2 refers to the second last item etc.

print(List[0], "and" , List[-8], "are same first one printed by using the positive index and second one is printed by using negative index")

#We can use the string slicing to print the List

# printing using the postive indexing and string slicing
# Format for String slicing
#  List[start:stop:step]

print(List[0:])

# using negative indexing and string slicing

print(List[-8:])

# one more example

print(List[1:7:2])
# will start from one and end before the 7 and moving/iterating by 2 steps

# There are to ways to insert elements into the list
# one is append

List.append("Add one")
print(List)

# second is insert 
# where we use the position and the data to insert

List.insert(0,"Zero")
print(List)

# we can also combine two separate lists into one by using extend

List1 = ['one','two','three']
List2 = [1,2,3]

List1.extend(List2)
print(List1)

# The methods used to remove the data from the list are remove, pop, delete and clear
# Remove - it is used to remove the data from the list based on the data

List.remove('Zero')
print(List)

# pop - it is used to remove the data from the list based on the indexing
# without mentioning the indexing in the pop function/method will remove the last element
List.pop(7)
print(List)

# del - it is similar to the pop but without mentioning the index it will delete entire list

del List1[0]
print(List1)
del List1
#print(List1)

#Loop through a list
for i in List:
    print(i)

#s ort the List

List3 = [1,5,9,2,0,8]
List3.sort()
print(List3)

# Sorting list Descending
List3.sort(reverse = True)
print(List3)

# Coping List
# using copy() function
List4 = List3.copy()
print(List4)

# using list() method
List5 = list(List4)
print(List5)

# using string slicing 
List6 = List5[:]
print(List6)

# Joining the lists
# using the '+' operator
List7 = ['a','b','c']
List8 = [1,2,3]
print(List7 + List8)

# using append
# this will append entire list as a single object
List7.append(List8)
print(List7)

for x in List8:
    List7.append(x)
print(List7)

# using extend
List7.extend(List8)
print(List7)
