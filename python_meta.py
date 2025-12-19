a = 5

del a #u can delete a variable like this,





string_1 = "u can get this in to the second line by putting \
character and it goes to next line , not this, / but this, \
see.."


#strings are indexed as well,
string_2 = "shevon"

print(string_2[1]) # - h

for char in string_2:
    print(char)

for char in string_2:
    print(char, end="")
print("\n")

print(len(string_2))





#type convertion in python

# two types,
# implicit(done automaticaly by the python compiler) -
a = 7        # int
b = 3.0      # float
c = a + b    # a is implicitly converted to float
print(c)     # Output: 10.0 (float)
print(type(c)) # <class 'float'>

# explicit (done manually) -
a = "1"         # str
b = "2"         # str
result = int(a) + int(b)   # explicit conversion to int
print(result)   # Output: 3



# to take input,
some_variable = input("u know what? give me somehting : ")

#to take variable type specific input,
name = str(input('What is your name? '))
age = int(input('What is your age? '))





#formatting output
print("heer is {1} and her is {0}".format('vinuki', 'pooji'))







# print(f'Your total bill is $ {bill_total:.2f}') - to get the decimal points


x = True
print(not x)  # Output: False

y = False
print(not y)  # Output: True

# Can also be used in conditions
age = 17
if not (age >= 18):     # if age is not 18 or bigger
    print("Not eligible.")  # Output: Not eligible.




#match statement, kind of new

http_status = 404

match http_status:
    case 200 | 201:      # 200 or 201
        print("OK")
    case 404:
        print("Not found")
    case _:
        print("Not found")   #this is the last piece if nothing matches




#enumerators, - producing pairs of the index and the item as you loop through it.

favorites = ['Creme Brulee', 'Apple Pie', 'Churros', 'Tiramisu', 'Chocolate Cake']


for index_variable_any_name , desserts in enumerate(favorites):
    print(index_variable_any_name, desserts)

#and u can trun this in to a dictionary easiuly

favorites_dictionary = dict(enumerate(favorites))
print(favorites_dictionary)




# in a list, u can add with insert or append,
#
# with insert the we gotta know the index,

favorites.insert(len(favorites), 'Chocolate Cake_2')
favorites.insert(6, 'Chocolate Cake_3')


#or we can add multiple items at a time like this,
favorites.extend([1, 2, 3])

print(favorites)


#or we can add to end just with append,
favorites.append('Chocolate Cake_4')


#and remove with ,the value known, not the index
favorites.remove('Chocolate Cake_4')

#or - to delete a index,
del favorites[2]

# we can use indexing as well, - can be done for inserting and updating
favorites[2:4] = [4,5]

#to remove in a slice, can use both del and normal slicing
del favorites[2:3]

favorites[2:3] = []



print(favorites)



