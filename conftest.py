import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver


load_dotenv()


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture
def base_url():
    return os.getenv("BASE_URL")


@pytest.fixture
def events_url():
    return os.getenv("EVENTS_URL")


@pytest.fixture
def user_credentials():
    return {
        "email": os.getenv("USER_EMAIL"),
        "password": os.getenv("USER_PASSWORD"),
    }