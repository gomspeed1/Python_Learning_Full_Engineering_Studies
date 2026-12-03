import AddSub


def test_add():
    assert AddSub.add(4,5) == 9


# all the assert in a Test must return a True value to pass
def test_subtract():
    assert True
    assert AddSub.subtract(4,5) == -1


# pytest skips it because it only collects standalone functions whose names start with test_ by default.
def test_pass_anyways():
    pass


# To run test on a specific function only, add double colon :: and then the function name after the file name
# python -m pytest Test_Addition.py::test_subtract

