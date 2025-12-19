from test_functions import multipication


#during assert testing, u dont pass values in the main test function
#but u pass them in the assert line function
def test_multiplication():
    assert multipication(4, 5) == 20
