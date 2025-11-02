import pytest


@pytest.fixture(scope="module")
def prework():
    print("this is pre work")

def test_test1(prework):
    print("this is test1")
@pytest.mark.smoke
def test_test2(prework):
    print("this is test2")