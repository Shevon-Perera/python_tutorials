#with reload function we can import modules multiple times in one run,
# without this the interpretor only reads the import lines only ones,

#the reload function is inside the importlib module

import importlib
import read_changes_module

def reload_function():
    try:
        importlib.reload(read_changes_module.file_reader())
    except ModuleNotFoundError:
        pass

#as u can see, we can reload it, so it is updated everytime,
