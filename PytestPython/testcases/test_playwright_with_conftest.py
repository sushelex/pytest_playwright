import os.path

from playwright.sync_api import Browser


def test_examples(page):
    page.goto("https://way2automation.com")
#    page.set_viewport_size({"height":1920, "width":1080})
    title = page.title()
    assert "Way" in title
    page.wait_for_timeout(3000)

def test_check_navigation(page):
    page.goto("https://way2automation.com")
    print(page.title())
    page.goto("https://www.nseindia.com")
    page.go_back()
    page.reload()
    page.go_forward()

def test_handling_dropdown(page):
    page.goto("https://www.wikipedia.com")
    page.select_option("select", label='Eesti')
    page.wait_for_timeout(3000)
    page.select_option("select", value="hi")
    page.wait_for_timeout(3000)
    page.select_option('select', index=2)
    page.wait_for_timeout(3000)
    options = page.locator('option').all()
    print(f'total language options:{len(options)}')

    for option in options:
        text = option.inner_text()
        lang = option.get_attribute("lang")
        print(f"{text}--->>{lang}")

def test_shadow_root(page):
    page.goto("chrome://downloads/")
    page.locator("#searchInput").fill("chrome")
    page.wait_for_timeout(3000)

def test_mouse_hover(page):
    page.goto("https://www.way2automation.com/")
    page.locator('//*[@id="menu-item-27580"]/a/span[2]').hover()
    page.locator('//*[@id="menu-item-27582"]/a/span[2]').click()

def test_slider(page):
    page.goto("https://jqueryui.com/resources/demos/slider/default.html")
    slider = page.locator('//*[@id="slider"]/span')
    boundary_box = slider.bounding_box()
    start_x = boundary_box['x']+boundary_box['width']/2
    start_y = boundary_box['y']+boundary_box['height']/2
    page.mouse.move(start_x, start_y)
    page.mouse.down()
    page.wait_for_timeout(4000)
    page.mouse.move(start_x+600, start_y)
    page.mouse.up()
    page.wait_for_timeout(4000)

def test_resize_element(page):
    page.goto("https://jqueryui.com/resources/demos/resizable/default.html")
    resize_element = page.locator(".ui-icon-gripsmall-diagonal-se")
    b_box = resize_element.bounding_box()
    start_x = b_box['x']+b_box['width']/2
    start_y = b_box['y']+b_box['height']/2
    page.mouse.move(start_x, start_y)
    page.mouse.down()
    page.wait_for_timeout(4000)
    page.mouse.move(start_x+600, start_y+600)
    page.mouse.up()
    page.wait_for_timeout(4000)

def test_drag_drop(page):
    page.goto("https://jqueryui.com/resources/demos/droppable/default.html")
    drag = page.locator("#draggable")
    drop = page.locator("#droppable")
    dargbox = drag.bounding_box()
    dropbox = drop.bounding_box()
    page.mouse.move(
        dargbox['x']+dargbox['width']/2,
        dargbox['y']+dargbox['height']/2
    )
    page.mouse.down()
    page.wait_for_timeout(2000)
    page.mouse.move(
        dropbox['x']+dropbox['width']/2,
        dropbox['y']+dropbox['height']/2
    )
    page.mouse.up()
    page.wait_for_timeout(2000)

def test_rclick(page):
    page.goto("https://www.way2automation.com/")
    page.locator("#menu-item-27621").click(button='right')
    page.wait_for_timeout(2000)

def test_alert(page):
    def dailog_handler(dialog):
        page.wait_for_timeout(1000)
        print("message on dialog>>")
        print(dialog.message)
        dialog.accept()
    page.on("dialog", dailog_handler)
    page.goto("https://mail.rediff.com/cgi-bin/login.cgi")
    page.locator('.signin-btn').click()
    page.wait_for_timeout(1000)

def test_popup(page):
    page.goto('https://sso.teachable.com/secure/673/identity/sign_up/otp', timeout=4000)

    with page.expect_popup() as popup_info:
        page.locator("text=Privacy").nth(0).click()

    popup = popup_info.value
    popup.locator("#header-sign-up-btn").click()
    popup.locator("#name").fill("susil")
    popup.wait_for_timeout(1500)

def test_screenshots(page):
    page.goto("https://www.abhibus.com")
    page.get_by_text("Hotels").first.evaluate("(element) =>{element.style.border = '3px solid red';}")
    page.get_by_text("Hotels").first.screenshot(path="screenshots/element.png")
    page.screenshot(path='screenshots/page.png')
    page.wait_for_timeout(2000)

def test_basic_auth(page, browser:Browser):
    context = browser.new_context(
        http_credentials={"username":"admin", "password":"admin"}
    )

    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/basic_auth")
    page.wait_for_timeout(2000)

def test_download(page):
    page.goto("https://www.selenium.dev/downloads/")
    with page.expect_download() as download_info:
        page.locator('a').get_by_text('4.34.0', exact=True).click()
    jar_downloaded = download_info.value
    project_dir = os.path.join(os.path.dirname(os.getcwd()),"downloads")
    os.makedirs(project_dir, exist_ok=True)
    file_path = os.path.join(project_dir, "selenium.jar")
    jar_downloaded.save_as(file_path)
    print(f"file_path>>{file_path}")