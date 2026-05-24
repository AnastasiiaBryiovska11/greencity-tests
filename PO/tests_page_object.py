import unittest
from time import sleep

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class TestGreenCityPageObject(unittest.TestCase):
    BASE_URL = "https://www.greencity.cx.ua/#/greenCity"
    EVENTS_URL = "https://www.greencity.cx.ua/#/greenCity/events"

    EMAIL = "anastasiia.b.second@gmail.com"
    PASSWORD = "1111Nnn/"

    def setUp(self):
        oprions = webdriver.ChromeOptions()
        self.driver = webdriver.Chrome(options=oprions)
        self.driver.implicitly_wait(1)
        self.driver.maximize_window()

    def tearDown(self):
        if self.driver:
            self.driver.quit()

    def login(self):
        page = BasePage(self.driver)
        sign_in_modal = page.open_sign_in_modal()
        sign_in_modal.login(self.EMAIL, self.PASSWORD)
        sleep(2)

    def test_registration(self):
        self.driver.get(self.EVENTS_URL)

        page = BasePage(self.driver)
        registration_modal = page.open_sign_up_modal()
        registration_modal.register(
            email="teest@test.com",
            first_name="Test",
            password="tEst/1234",
            repeat_password="tEst/1234"
        )

        sleep(2)
        error_text = registration_modal.get_error_message_text()
        if error_text:
            print("User already exists")
            print(error_text)
            registration_modal.close()
        else:
            print("No error message — user probably created")

    def test_event_filter(self):
        self.driver.get(self.BASE_URL)

        self.login()
        page = BasePage(self.driver)
        events_page = page.navigate_to_events()
        sleep(2)
        events_page.check_event_filters()

    def test_create_event(self):
        self.driver.get(self.BASE_URL)

        self.login()
        page = BasePage(self.driver)
        events_page = page.navigate_to_events()
        sleep(2)
        create_event_page = events_page.open_create_event_form()
        sleep(2)
        create_event_page.create_online_social_event(
            title="testIvent2",
            description="Мій текстnnnnn",
            finish_time="23:00",
            link="https://www.google.com/"
        )

        print("Create Event")


if __name__ == "__main__":
    unittest.main()
