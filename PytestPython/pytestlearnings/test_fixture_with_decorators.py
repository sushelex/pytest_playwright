import pytest


@pytest.fixture(scope="module")
def setup():
    print("setup db connection")

    yield
    print("db connection closed")

@pytest.fixture(scope="function")
def before():
    print("browser launched")

    yield
    print("browser is closed")

@pytest.mark.usefixtures("setup", "before")
def test_do_login():
    print("login successful")

def test_user_reg(before, setup):
    print("test user reg")