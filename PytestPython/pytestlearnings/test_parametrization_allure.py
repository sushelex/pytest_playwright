import allure
import pytest
from allure_commons.types import AttachmentType


def get_data():
    return [
        ("user1", "password1"),
        ("user2", "password2"),
        ("user3", "password3")
    ]

@allure.feature("test login")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Test sushil title")
@pytest.mark.usefixtures('sc_on_failure')
@pytest.mark.parametrize("username, password", get_data())
def test_use_parameterization(page, username, password):
    with allure.step("test rediffmail login"):
        print("username>"+username,"<<<>>>", "password>>",password)
        page.locator('#login').fill(username)
        page.locator("#password").fill(password)
#        allure.attach(page.screenshot(path="screenshot/page1png"), name="test", attachment_type=AttachmentType.PNG)


@pytest.fixture(autouse=True)
def launchApplication(page):
    page.goto("https://mail.rediff.com/cgi-bin/login.cgi")
