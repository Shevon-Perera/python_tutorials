#lets make a function to reload a file directory reader,
import os

def file_reader():
    content = os.listdir(r'C:\Users\kkdsh\Desktop\python_moules_frameworks\python tutorial\Reload_function')
    print("Contents are :",content)

file_reader()
