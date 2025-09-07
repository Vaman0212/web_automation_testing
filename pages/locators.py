class LoginPageLocators(object):
    """A class for login page locators. All login page locators should come here"""
    login_link = ("xpath", "//*[text()='Test Login Page']")
    username_field = ("id", "username")
    password_field = ("id", "password")
    login_btn = ("xpath", "//button[@type='submit']")
    username_error = ("xpath", "//div[@id='flash']/b[text()='Your username is invalid!']")
    password_error = ("xpath", "//div[@id='flash']/b[text()='Your password is invalid!']")
