#Only one else block can be included,
# which runs if no exception occurs,
# and one finally block runs regardless of errors.

def some_function(num1, num2):
    try :
        result = num1/num2
    except ZeroDivisionError as e:
        print("the error is " + e)
    except TypeError as e:
        print("the error is " + e)
    except Exception as e:
        print("the error is " + e.__class__.__name__)    #the error is ZeroDivisionError - tells the class name directly
    else:
        print(result)
    finally:
        print("finally")



def open_and_read_file(filename):
    try:
        f = open(filename, "r")
        content = f.read()
        f.close()
    except FileNotFoundError as e:
        print(f"File error: {e}")
    except IOError as e:
        print(f"Input/output error: {e}")
    else:
        print("File read successfully.")
        return content
    finally:
        print("Finished attempting to read the file")


# Catching multiple exceptions in one block

def parse_and_divide(s1, s2):
    try:
        num1 = int(s1)
        num2 = int(s2)
        return num1 / num2
    except (ValueError, TypeError) as e:
        print(f"Conversion error or wrong type: {e}")
    except ZeroDivisionError as e:
        print(f"Division error: {e}")