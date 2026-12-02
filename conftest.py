import pytest
from typing import Generator
from pages.login_page import LoginPage
from pages.dashboard import Dashboard
from pages.user_menu import UserMenu
from _pytest.config.argparsing import Parser
from utils.browser_factory import browser_init
from base.selenium_driver import SeleniumDriver
from selenium.webdriver.remote.webdriver import WebDriver
from utils.constants import BROWSER_TYPE_CL, FIREFOX, CHROME, EDGE, STORE


def pytest_addoption(parser: Parser) -> None:
    parser.addoption(
        BROWSER_TYPE_CL, action=STORE, choices=(CHROME, FIREFOX, EDGE), default=FIREFOX
    )


@pytest.fixture(scope="session")
def driver_initialization(
    request: pytest.FixtureRequest,
) -> Generator[WebDriver, None, None]:
    driver = browser_init(browser_name=request.config.getoption(BROWSER_TYPE_CL))
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def selenium_driver(driver_initialization: WebDriver) -> SeleniumDriver:
    return SeleniumDriver(driver_initialization)


@pytest.fixture(scope="function")
def login_in(selenium_driver: SeleniumDriver) -> None:
    login_page = LoginPage(selenium_driver)
    login_page.open_orangehrm()
    login_page.enter_credentials()
    login_page.selenium_driver.element_click(login_page.LOGIN_BTN)
    dashboard = Dashboard(selenium_driver)
    dashboard.wait_for_dashboard_to_load()


@pytest.fixture(scope="function")
def log_out(selenium_driver: SeleniumDriver) -> None:
    user_menu = UserMenu(selenium_driver)
    user_menu.logout_orm()
    login_page = LoginPage(selenium_driver)
    login_page.validate_login_page()
