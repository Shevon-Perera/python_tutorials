#Tuples support slicing because they are ordered, immutable sequences.
#Sets do not support slicing because they are unordered collections.


tuple_1 = ("apple", "banana", "cherry",1,2,3)    # can contain multiple element types,

#cant add or remove, only can access them with index
print(tuple_1[0])


# these only create new tuple,
tup = (1, 2, 3)
print(tup + (4, 5))    # (1, 2, 3, 4, 5)
print(tup * 2)         # (1, 2, 3, 1, 2, 3)

#but can go through the loop
for element in tup:
    print(element,end='')




#lets go with sets, the difference here is no duplicate values,

set_1 = {1, 2, 3, 'foo', 'bar'}

print(set_1)

s_1 = {1, 2, 3, 4}
s_2 = {3, 4, 5, 6}

print(s_1 | s_2)  # this is called union, these combine the sets,
print(s_1 & s_2)  # this is called intersection, it prints commmon elemtns
print(s_1 - s_2)  # this is called difference, its like 1,2,3,4 - 3,4,5,6 = 1,2  (Items in s1 not in s2)
print(s_1 ^ s_2)  # Items in s1 or s2 but not both, called symmetric.difference


#set is unordered, so only works with elements 
s_1.add(5)
s_1.update({'foo', 'bar'})
s_1.remove('bar')
print(s_1)

