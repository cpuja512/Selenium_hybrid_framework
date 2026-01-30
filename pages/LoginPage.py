from .BasePage import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "log-in")
    REMEMBER_ME_CHECKBOX = (By.CLASS_NAME, "form-check-input")
    SUBMIT_BTN = (By.ID, "submit")
    ERROR_MSG_TXT_BOX = (By.ID, "error")
    
    def enter_username(self, username):
        self.enter_text(self.USERNAME_INPUT, username)                   

    def enter_password(self, password):
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.click_element(self.LOGIN_BUTTON)

    def click_submit_button(self):
        self.click_element(self.SUBMIT_BTN)

    def click_remember_me_checkbox(self):
        self.click_element(self.REMEMBER_ME_CHECKBOX)

    def capture_evidence(self, file_path):
        self.take_evidence(file_path)

    def get_element_text(self, locator):
        return super().get_element_text(locator)