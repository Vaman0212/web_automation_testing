from pages.action import Action
from pages.locators import LoginPageLocators

class LoginPage:
    def __init__(self, driver):
        self.action = Action(driver)
        self.action.open_website("https://practice.expandtesting.com/")

    def click_login_link(self):
        self.action.click(*LoginPageLocators.login_link)

    def enter_username(self, username):
        self.action.clear(*LoginPageLocators.username_field)
        self.action.send_text(*LoginPageLocators.username_field, username)

    def enter_password(self, password):
        self.action.clear(*LoginPageLocators.password_field)
        self.action.send_text(*LoginPageLocators.password_field, password)
    
    def click_login_btn(self):
        self.action.click(*LoginPageLocators.login_btn)
    
    def check_login_success(self):
        return self.action.get_url()
    
    def check_username_error(self):
        return self.action.element_displayed(*LoginPageLocators.username_error)
    
    def check_password_error(self):
        return self.action.element_displayed(*LoginPageLocators.password_error)

