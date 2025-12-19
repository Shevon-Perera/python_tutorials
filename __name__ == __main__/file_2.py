import file_1

print(f"__name__ of file_2 is {__name__}")

'''
__name__ is : file_1
__name__ of file_2 is __main__
'''

# so the basic thing is this, the current running files __name__ is __main__
# if the file gets imported, the running file is not the imported file anymore,
# the file imported runs automatically, in there the name is no longer main and it is file_1




