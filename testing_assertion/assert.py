#we use asserts to check logical expressions,
#if something is right, then no error,
#if somethign is wrong, then AssertionError

#we do this with the assert keyword
try:
    assert 10>2
    print("Assertion passed")
except AssertionError:
    print("Assertion error")



try:
    assert 2>10
    print("Assertion passed")
except AssertionError:
    print("Assertion error")

