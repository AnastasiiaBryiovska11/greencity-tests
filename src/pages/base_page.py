import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Base class for all Page Objects."""

    BODY = (By.TAG_NAME, "body")

    def __init__(self, driver: WebDriver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Open page: {url}")
    def open(self, url: str):
        self.driver.get(url)
        return self

    def find(self, locator: tuple):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator: tuple):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def wait_visible(self, locator: tuple):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: tuple):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Click element")
    def click(self, locator: tuple):
        element = self.wait_clickable(locator)
        element.click()
        return element

    @allure.step("Click element with JavaScript")
    def click_with_js(self, locator: tuple):
        element = self.wait_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)
        return element

    @allure.step("Type text")
    def type_text(self, locator: tuple, text: str):
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(text)
        return element

    def click_body(self):
        self.click(self.BODY)


    def wait_url_contains(self, text: str):
        return self.wait.until(EC.url_contains(text))
