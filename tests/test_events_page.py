import allure

from src.components.header import Header
from src.pages.base_page import BasePage
from src.pages.events_page import EventsPage


@allure.feature("GreenCity UI")
@allure.story("Registration modal")
def test_registration(driver, events_url):
    BasePage(driver).open(events_url)

    registration_modal = Header(driver).open_sign_up_modal()

    registration_modal.register(
        email="teest1@test.com",
        first_name="Test",
        password="tEst/1234",
        repeat_password="tEst/1234",
    )

    error_text = registration_modal.get_error_message_text()

    if error_text:
        registration_modal.close()

    assert error_text is not None or driver.current_url == events_url


@allure.feature("GreenCity UI")
@allure.story("Events filters")
def test_event_filter(driver, events_url, user_credentials):
    page = BasePage(driver)
    page.open(events_url)

    Header(driver).open_sign_in_modal().login(**user_credentials)

    page.wait_url_contains("profile")
    page.open(events_url)

    events_page = EventsPage(driver)
    events_page.check_event_filters()

    assert "events" in driver.current_url


@allure.feature("GreenCity UI")
@allure.story("Create event")
def test_create_event(driver, events_url, user_credentials):
    page = BasePage(driver)
    page.open(events_url)

    Header(driver).open_sign_in_modal().login(**user_credentials)

    page.wait_url_contains("profile")
    page.open(events_url)

    events_page = EventsPage(driver)

    create_event_page = events_page.open_create_event_form()

    create_event_page.fill_online_social_event_form(
        title="testEvent2",
        description="Мій тестовий опис події",
        finish_time="23:00",
        link="https://www.google.com/",
    )

    assert "events" in driver.current_url
