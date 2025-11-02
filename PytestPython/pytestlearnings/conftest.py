import allure
import pytest
from allure_commons.types import AttachmentType
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright

@pytest.fixture(params=["chrome", "firefox"],scope="session")
def browser(request, playwright_instance):
    browser_type = request.param
    if browser_type == "chrome":
        browser = playwright_instance.chromium.launch(headless=False)  # or True for headless
    if browser_type == 'firefox':
        browser = playwright_instance.firefox.launch(headless=False)  # or True for headless

    yield browser
    browser.close()

@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context):
    global page
    page = context.new_page()
#    page.set_viewport_size({"width":1280, "height":1080})
    yield page
    page.close()

@pytest.fixture()
def sc_on_failure(request):
    yield
    item = request.node
    if item.rep.call.failed:
        allure.attach(page.screenshot(path="screenshot/page1png"), name="test", attachment_type=AttachmentType.PNG)
