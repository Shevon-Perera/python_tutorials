#can have multiple variable type keys and elements,
#cant do slicing
#no duplicaate keys

dictionary_example = {1:'first element', "key_2" : 'second element'}

#getting access by key,
print(dictionary_example.keys())  #prints all keys
print(dictionary_example.values()) #prints all values
print(dictionary_example.items()) #prints key value pairs

print(dictionary_example[1])  #prints the value of the key

#printing the keys in a loop,
for key, value in dictionary_example.items():
    print(key, value)


#adding or updating
dictionary_example['key'] = 'new value'

#updating existing key
dictionary_example[1] = 'new updated value'


#deleting a key
dictionary_example.pop('key')

#this just pops, so if u want to catch it, assign a variable to it

print(dictionary_example)


