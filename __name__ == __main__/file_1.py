

print(f"__name__ is : {__name__}")

if __name__ == "__main__":
    print(f"__name__ is {__name__}")


#so where does if __name__ == "__main__": comes in to play?
# when this file is imported , the statements that we dont want to run can be in here, because when this file is imported
# the __name__ becomes file_1