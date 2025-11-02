import pytest


def get_data():
    return [
        ("sushil", "pass1"),
        ("kumar", "pass2"),
        ("gupta", "pass3")
    ]

@pytest.mark.parametrize("uname, pword", get_data())
def test_param(page, uname, pword):
    page.locator("#login1").fill(uname)
    page.wait_for_timeout(3000)
    page.locator("#password").fill(pword)
    print(f"username{uname}")
    print(f"password{pword}")


@pytest.fixture(autouse=True)
def pre_execution(page):
    page.goto("https://mail.rediff.com/cgi-bin/login.cgi")
