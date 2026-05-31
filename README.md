# GreenCity UI Tests

Automated UI tests for the GreenCity web application.

## Tech Stack

- Python
- Selenium WebDriver
- Pytest
- Allure Report
- Page Object Model
- Component-based approach


## Project Structure

```text
greencity-tests/
├── src/
│   ├── components/
│   │   ├── base_component.py
│   │   ├── header.py
│   │   ├── filter_panel.py
│   │   └── event_card.py
│   ├── pages/
│   │   ├── base_page.py
│   │   ├── events_page.py
│   │   ├── create_event_page.py
│   │   ├── registration_modal.py
│   │   └── sign_in_modal.py
│   └── __init__.py
├── tests/
│   └── test_events_page.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
BASE_URL=https://www.greencity.cx.ua/#/greenCity
EVENTS_URL=https://www.greencity.cx.ua/#/greenCity/events

USER_EMAIL=your_email
USER_PASSWORD=your_password
```

The `.env` file is ignored by Git and should not be committed.

## Run Tests

```bash
python -m pytest
```

Or run tests with Allure results:

```bash
python -m pytest --alluredir=allure-results
```

## Generate Allure Report

```bash
allure serve allure-results
```

## Notes

The project uses Page Object Model and component-based architecture.

The `test_create_event` test fills in the event creation form but does not publish the event, so it does not create real events on the website.