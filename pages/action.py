from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


class Action:
    def __init__(self, driver):
        self.driver = driver

    # Browser Interactions
    # Open Webpage
    def open_website(self, url):
        try:
            self.driver.get(url)
        except:
            raise Exception("Could not open specified URL!")

    # Close tab
    def close_tab(self):
        try:
            self.driver.close()
            self.driver.switch_to.window(self.original_window)
        except:
            raise Exception("Could not close the tab!")

    # Get title
    def get_title(self):
        try:
            return self.driver.title
        except:
            raise Exception("Could not get the browser title!")

    # Get current URL
    def get_url(self):
        try:
            return self.driver.current_url
        except:
            raise Exception("Could not fetch current URL!")

    # Refresh the current page
    def refresh_page(self):
        try:
            return self.driver.refresh()
        except:
            raise Exception("Could not refresh the current page!")

    # Finding Web Element
    def find_element(self, by, element):
        try:
            match by:
                case "id":
                    return self.driver.find_element(By.ID, element)
                case "name":
                    return self.driver.find_element(By.NAME, element)
                case "class":
                    return self.driver.find_element(By.CLASS_NAME, element)
                case "tag":
                    return self.driver.find_element(By.TAG_NAME, element)
                case "link":
                    return self.driver.find_element(By.LINK_TEXT, element)
                case "partial_link":
                    return self.driver.find_element(By.PARTIAL_LINK_TEXT, element)
                case "css":
                    return self.driver.find_element(By.CSS_SELECTOR, element)
                case "xpath":
                    return self.driver.find_element(By.XPATH, element)
        except:
            raise Exception("Element not found!")

    # Element Interactions
    # Click
    def click(self, by, element):
        try:
            self.find_element(by, element).click()
        except:
            raise Exception("Click operation was unsuccessful!")

    # Enter text
    def send_text(self, by, element, text):
        try:
            self.find_element(by, element).send_keys(text)
        except:
            raise Exception("Could not enter text!")

    # Send keyboard key
    def send_key(self, by, element, key):
        try:
            match key:
                case "enter":
                    self.find_element(by, element).send_keys(Keys.ENTER)
                case "tab":
                    self.find_element(by, element).send_keys(Keys.TAB)
        except:
            raise Exception("Could not send a key!")

    # Clear
    def clear(self, by, element):
        try:
            self.find_element(by, element).clear()
        except:
            raise Exception("Could not clear element!")

    # Information about Web element
    # Get text content
    def get_text(self, by, element):
        try:
            return self.find_element(by, element).text
        except:
            raise Exception("Could not fetch the text!")

    # Is Displayed
    def element_displayed(self, by, element):
        try:
            return self.find_element(by, element).is_displayed()
        except:
            raise Exception("Element is not visible!")

    # Actions API
    def move_to_element(self, by, element):
        try:
            hover = self.find_element(by, element)
            ActionChains(self.driver).move_to_element(hover).perform()
        except:
            raise Exception("Could not move to specified element!")

    # Scroll
    def scroll(self, X, Y):
        try:
            ActionChains(self.driver).scroll_by_amount(X, Y).perform()
        except:
            raise Exception("Could not scroll by specified amount!")

    # Window Interactions
    # Switch to tab
    def switch_tab(self):
        try:
            self.original_window = self.driver.current_window_handle
            for window_handle in self.driver.window_handles:
                if window_handle != self.original_window:
                    self.driver.switch_to.window(window_handle)
                    break
        except:
            raise Exception("Could not switch the tab!")

    # Switch to iFrame
    def switch_to_iframe(self, by, element):
        try:
            self.driver.switch_to.frame(self.find_element(by, element))
        except:
            raise Exception("Could not find the iFrame!")

    # Switch to Default Frame
    def switch_to_default(self):
        try:
            self.driver.switch_to.default_content()
        except:
            raise Exception("Could not switch back to main frame!")
