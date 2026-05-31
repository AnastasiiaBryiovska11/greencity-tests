import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BaseComponent:

    def __init__(self, driver: WebDriver, root: WebElement | None = None, timeout: int = 15):
        self.driver = driver
        self.root = root
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator: tuple):
        if self.root:
            return self.root.find_element(*locator)
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator: tuple):
        if self.root:
            return self.root.find_elements(*locator)
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def wait_visible(self, locator: tuple):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: tuple):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Click component element")
    def click(self, locator: tuple):
        element = self.wait_clickable(locator)
        element.click()
        return element

    @allure.step("Click component element with JavaScript")
    def click_with_js(self, locator: tuple):
        element = self.wait_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)
        return element

    @allure.step("Type text in component")
    def type_text(self, locator: tuple, text: str):
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(text)
        return element
