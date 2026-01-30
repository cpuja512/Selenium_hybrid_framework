import pytest
from pages.LoginPage import LoginPage
from utils.excel_reader import ExcelReader
from utils.csv_reader import CsvReader
from configs.config import LOGIN_URL
from configs.config import LOGIN_URL_csv

excel_data = ExcelReader.read_excel("testdata/TestData.xlsx")
csv_data = CsvReader.read_csv("testdata/RequiredData.csv")

@pytest.mark.parametrize("data", excel_data)
def test_login(browser, data):
    browser.get(LOGIN_URL)
    login_page = LoginPage(browser)
    
    login_page.enter_username(data['username'])
    login_page.enter_password(data['password'])
    
    if data.get('remember_me', 'no').lower() == 'yes':
        login_page.click_remember_me_checkbox()
    
    login_page.click_login_button()
    login_page.capture_evidence(f"screenshots/login_{data['username']}.png")
    
    # Add assertions here based on expected outcomes
    # For example, check for successful login message or redirection

@pytest.mark.parametrize("data", csv_data)
def test_invalidlogin_csv(browser, data):
    browser.get(LOGIN_URL_csv)
    login_page = LoginPage(browser)
    
    login_page.enter_username(data['uid'])
    login_page.enter_password(data['pwd'])
    

    
    login_page.click_submit_button()
    error_message = login_page.get_element_text(login_page.ERROR_MSG_TXT_BOX)
    print(f"Error Message: {error_message}")
    if error_message == "Your username is invalid!" or error_message == "Your password is invalid!":
        print("Invalid username or password provided.")
        login_page.capture_evidence(f"screenshots/invalidlogin_csv_{data['uid']}.png")
    else:
        print("Login successful.")
        login_page.capture_evidence(f"screenshots/login_csv_{data['uid']}.png")
    
    # Add assertions here based on expected outcomes
    # For example, check for successful login message or redirection