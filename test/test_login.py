from pages.login_page import LoginPage
import allure

@allure.feature('Login')
@allure.story('Login functionality with invalid credentials')
class TestLogin:

    @allure.severity(allure.severity_level.NORMAL)
    @allure.story('Attempt to log in with valid credentials')
    @allure.testcase("https://practice.expandtesting.com/login", "Login Test")
    def test_successful_login(self, driver):
        self.login_page = LoginPage(driver)
        self.login_page.click_login_link()
        self.login_page.enter_username("practice")
        self.login_page.enter_password("SuperSecretPassword!")
        self.login_page.click_login_btn()

        assert self.login_page.check_login_success() == "https://practice.expandtesting.com/secure"
    
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story('Attempt to log in with invalid username')
    @allure.testcase("https://practice.expandtesting.com/login", "Login Test")
    def test_invalid_username(self, driver):
        self.login_page = LoginPage(driver)
        self.login_page.click_login_link()
        self.login_page.enter_username("hey")
        self.login_page.enter_password("SuperSecretPassword!")
        self.login_page.click_login_btn()

        assert self.login_page.check_username_error() == True

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story('Attempt to log in with invalid password')
    @allure.testcase("https://practice.expandtesting.com/login", "Login Test")
    def test_invalid_password(self, driver):
        self.login_page = LoginPage(driver)
        self.login_page.click_login_link()
        self.login_page.enter_username("practice")
        self.login_page.enter_password("SuperSecretPassword")
        self.login_page.click_login_btn()

        assert self.login_page.check_password_error() == True

