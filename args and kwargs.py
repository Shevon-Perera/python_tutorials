def args_example(*args):
    sum = 0

    for arg in args:
        sum += arg

    return sum
# so we can pass as many as arguments we like using args,
# we can loop through the arguments



def kwargs_example(**kwargs):
    sum = 0

    for key, value in kwargs.items():
        sum += value

    return round(sum, 2)
# with kwargs, we can pass as many as key value pair arguments,
# the passing arguments key and value both has to be in the loop,
# in the loop , we are looping the kwargs.items() , not just kwargs,
# caus we are passing key value pairs
# when we are passing the key value pairs in the function,
# it should be like key1 = value1, not key1:value1



print(args_example(1,2,3,4,5))

print(kwargs_example(key1 = 23.98, key2 = 90.98, key3 = 87.09 ))