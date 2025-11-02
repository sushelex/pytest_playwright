import allure
import pytest
import openpyxl
def test_data_provider():
    workbook = openpyxl.load_workbook("../excel_data/loginData_excel.xlsx")
    sheet = workbook["Sheet1"]
    rmc = sheet.max_row
    cmc = sheet.max_column
    main_list = []
    for r in range(2, rmc+1):
        itr_list = []
        for c in range(1, cmc+1):
            val = sheet.cell(row=r, column=c).value
            itr_list.insert(c, val)
        print("itr_list>>", itr_list)
        main_list.insert(r, itr_list)
        print("main list>>", main_list)

    return main_list


@allure.feature("Login data provider")
@pytest.mark.parametrize("username, password", test_data_provider())
def test_login(page, username, password):
    page.locator("#name").fill(username)
    page.locator("#email").fill(password)
    page.wait_for_timeout(2000)


@pytest.fixture(autouse=True)
def launch_application(page):
    page.goto("https://sso.teachable.com/secure/673/identity/sign_up/otp")