import pytest


def get_data():
    return [
        ("user1", "password1"),
        ("user2", "password2"),
        ("user3", "password3")
    ]

@pytest.mark.parametrize("username, password", get_data())
def test_use_parameterization(username, password):
    print("username>"+username,"<<<>>>", "password>>",password)

