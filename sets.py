#creating sets
my_set = {1, 2, 3, 4, 5}
print(my_set)

#set with duplicate values
my_set = {1, 2, 3, 4, 5, 1, 2}
print(my_set)

#empyt set
my_set = set()
print(my_set)

#set with different data types
my_set = {1, "Hello", 3.14, (1, 2, 3)}
print(my_set)

#accessing set elements
my_set = {1, 2, 3, 4, 5}
print(3 in my_set)
print(6 in my_set)

for item in my_set:
    print(item)
    
#adding elements to a set
my_set = {1, 2, 3}
my_set.add(4)
print(my_set)   
my_set.update([5, 6, 7])
print(my_set)


#removing elements from a set
my_set = {1, 2, 3, 4, 5}
my_set.remove(3)
print(my_set)
my_set.discard(4)
print(my_set)
my_set.discard(10)  # does not raise an error
print(my_set)
my_set.clear()
print(my_set)