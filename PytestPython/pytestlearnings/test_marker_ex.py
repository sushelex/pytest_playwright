import pytest


def test_do_login():
    print("login successful")

def test_user_reg():
    print("test user reg")

def test_check_email():
    print("test email")

@pytest.mark.sushil
def test_marker_use():
    print("testing marker sushil")

@pytest.mark.dmart
def test_marker_use1():
    print("testing maker dmart")

@pytest.mark.skip
def test_how_to_skip():
    print("this test is skipped")