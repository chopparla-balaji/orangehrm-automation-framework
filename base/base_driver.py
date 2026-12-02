from abc import ABC, abstractmethod
from utils.type_checker import Locator, StringType, IntType
from selenium.webdriver.remote.webelement import WebElement
from utils.constants import IMPLICIT_WAIT, EXPLICIT_WAIT, VISIBLE_TEXT


class BaseDriver(ABC):

    @abstractmethod
    def find_element(self, locator: Locator) -> WebElement: ...

    @abstractmethod
    def open_url(self, url: StringType) -> None: ...

    @abstractmethod
    def find_elements(self, locator: Locator) -> list[WebElement]: ...

    @abstractmethod
    def send_keys(self, locator: Locator, value: StringType | IntType) -> None: ...

    @abstractmethod
    def element_click(self, locator: Locator) -> None: ...

    @abstractmethod
    def get_text(self, locator: Locator) -> StringType: ...

    @abstractmethod
    def execute_script(
        self, script: StringType, web_element: WebElement | None = None
    ) -> None: ...

    @abstractmethod
    def validate_page_title(self) -> None: ...

    @abstractmethod
    def window_scroll(self, scroll_val: IntType) -> None: ...

    @abstractmethod
    def scroll_into_view(self, locator: Locator) -> None: ...

    @abstractmethod
    def implicit_wait(self, timeout: IntType = IMPLICIT_WAIT) -> None: ...

    @abstractmethod
    def upload_file(self, locator: Locator, file: StringType) -> None: ...

    @abstractmethod
    def select_dropdown_option(
        self,
        locator: Locator,
        value: StringType | IntType,
        select_type: StringType = VISIBLE_TEXT,
    ) -> None: ...

    @abstractmethod
    def field_results(self, locator: Locator, value: StringType | IntType) -> None: ...

    @abstractmethod
    def select_option_element(
        self,
        locator: Locator,
        value: StringType | IntType,
        timeout: IntType = EXPLICIT_WAIT,
    ) -> None: ...

    @abstractmethod
    def wait_until_element_clickable(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None: ...

    @abstractmethod
    def wait_until_element_present(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None: ...

    @abstractmethod
    def wait_until_element_visible(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None: ...

    @abstractmethod
    def wait_until_element_in_visible(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None: ...

    @abstractmethod
    def wait_until_frame_available_and_switch(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None: ...
