from typing import Callable
from base.base_driver import BaseDriver
from utils.page_titles import PAGE_TITLE
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from utils.type_checker import Locator, StringType, IntType
from utils.page_validation_errors import PageValidationError
from selenium.webdriver.support import expected_conditions as ec
from utils.constants import IMPLICIT_WAIT, EXPLICIT_WAIT, VISIBLE_TEXT, VALUE, INDEX


class SeleniumDriver(BaseDriver):

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def open_url(self, url: StringType) -> None:
        self.driver.get(url)

    def find_element(self, locator: Locator) -> WebElement:
        self.implicit_wait()
        return self.driver.find_element(*locator)

    def find_elements(self, locator: Locator) -> list[WebElement]:
        self.implicit_wait()
        return self.driver.find_elements(*locator)

    def send_keys(self, locator: Locator, value: StringType | IntType) -> None:
        web_element = self.find_element(locator)
        web_element.clear()
        web_element.send_keys(StringType(value))

    def element_click(self, locator: Locator) -> None:
        self.find_element(locator).click()

    def get_text(self, locator: Locator) -> StringType:
        return self.find_element(locator).text

    def execute_script(
        self, script: StringType, web_element: WebElement | None = None
    ) -> None:
        if web_element:
            self.driver.execute_script(script, web_element)
        else:
            self.driver.execute_script(script)

    def validate_page_title(self) -> None:
        assert self.driver.title == PAGE_TITLE, PageValidationError.PAGE_TITLE_MISMATCH

    def window_scroll(self, scroll_val: IntType) -> None:
        self.implicit_wait()
        self.execute_script(f"window.scrollTo(0, {scroll_val})")

    def scroll_into_view(self, locator: Locator) -> None:
        web_element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true)", web_element)

    def implicit_wait(self, timeout: IntType = IMPLICIT_WAIT) -> None:
        self.driver.implicitly_wait(timeout)

    def upload_file(self, locator: Locator, file: StringType) -> None:
        self.find_element(locator).send_keys(file)

    def select_dropdown_option(
        self,
        locator: Locator,
        value: StringType | IntType,
        select_type: StringType = VISIBLE_TEXT,
    ) -> None:
        web_element = self.find_element(locator)
        if select_type == VISIBLE_TEXT:
            Select(web_element).select_by_visible_text(StringType(value))
        elif select_type == VALUE:
            Select(web_element).select_by_value(StringType(value))
        elif select_type == INDEX and type(value) is IntType:
            Select(web_element).select_by_index(IntType(value))

    def field_results(self, locator: Locator, value: StringType | IntType) -> None:
        web_element = self.find_element(locator)
        web_element.clear()
        web_element.send_keys(StringType(value))
        web_element.send_keys(Keys.ENTER)

    def select_option_element(
        self,
        locator: Locator,
        value: StringType | IntType,
        timeout: IntType = EXPLICIT_WAIT,
    ) -> None:
        opt_value = (locator[0], locator[1].format(option=value))
        self.wait_until_element_visible(opt_value, timeout=timeout)
        self.find_element(opt_value).click()

    def wait_until_element_clickable(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None:
        self.web_driver_wait(ec.element_to_be_clickable(locator), timeout)

    def wait_until_element_present(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None:
        self.web_driver_wait(ec.presence_of_element_located(locator), timeout)

    def wait_until_element_visible(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None:
        self.web_driver_wait(ec.visibility_of_element_located(locator), timeout)

    def wait_until_element_in_visible(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None:
        self.web_driver_wait(ec.invisibility_of_element_located(locator), timeout)

    def wait_until_frame_available_and_switch(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None:
        self.web_driver_wait(
            ec.frame_to_be_available_and_switch_to_it(locator), timeout
        )

    def web_driver_wait(
        self, expected_condition: Callable, timeout: IntType = EXPLICIT_WAIT
    ) -> None:
        WebDriverWait(self.driver, timeout).until(expected_condition)
