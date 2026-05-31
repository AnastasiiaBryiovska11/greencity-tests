from selenium.webdriver.common.by import By

from src.components.base_component import BaseComponent


class EventCard(BaseComponent):
    TITLE = (By.CSS_SELECTOR, ".event-title, .title")

    def get_title(self) -> str:
        return self.find(self.TITLE).text
