from typing import Final
from utils.type_checker import Locator, BoolType, StringType
from selenium.webdriver.common.by import By
from base.selenium_driver import SeleniumDriver


class AddReports:

    REPORT_NAME: Final[Locator] = (By.XPATH, "(//form/descendant::input)[1]")
    SELECTION_CRITERIA: Final[Locator] = (
        By.XPATH,
        "//div[@tabIndex='0']/ancestor::div[2]",
    )
    INCLUDE: Final[Locator] = (By.XPATH, "(//div[@tabIndex='0'])[2]/ancestor::div[2]")
    SELECT_DISPLAY_FIELD_GROUP: Final[Locator] = (
        By.XPATH,
        "(//div[@tabIndex='0'])[3]/ancestor::div[2]",
    )
    SELECT_DISPLAY_FIELD: Final[Locator] = (
        By.XPATH,
        "(//div[@tabIndex='0'])[4]/ancestor::div[2]",
    )

    CANCEL: Final[Locator] = (By.XPATH, "//form/descendant::button[@type='button']")
    SAVE: Final[Locator] = (By.XPATH, "//form/descendant::button[@type='submit']")


class Reports:

    REPORT_NAME: Final[Locator] = (By.XPATH, "(//form/descendant::input)[1]")
    RESET: Final[Locator] = (By.XPATH, "//form/descendant::button[@type='button']")
    SEARCH_REPORTS: Final[Locator] = (
        By.XPATH,
        "//form/descendant::button[@type='submit']",
    )
    ADD_REPORTS: Final[Locator] = (
        By.XPATH,
        "//form/following::button[@type='button'][1]",
    )
    REPORTS_HEADER: Final[Locator] = (
        By.XPATH,
        "//header/descendant::nav[1]/descendant::ul[1]/descendant::li[4]",
    )


class EditReports:

    INCLUDE_HEADER: Final[Locator] = (
        By.XPATH,
        "(//input[@type='checkbox'])[1]/following::span[1]",
    )
    DELETE_LABEL: Locator = (By.XPATH, "//span[normalize-space()='{label}']/child::i")


class ManageReports:

    REPORT_HEADER: Final[Locator] = (
        By.XPATH,
        "//header/descendant::nav[1]/descendant::ul[1]/descendant::li[4]",
    )

    def __init__(self, selenium_driver: SeleniumDriver) -> None:
        self.selenium_driver = selenium_driver

    def wait_for_reports_to_load(self, is_landing: BoolType = True) -> None:
        if is_landing:
            self.selenium_driver.element_click(self.REPORT_HEADER)
        self.selenium_driver.wait_until_element_present(Reports.REPORT_NAME)
        self.selenium_driver.wait_until_element_clickable(Reports.RESET)
        self.selenium_driver.wait_until_element_clickable(Reports.SEARCH_REPORTS)
        self.selenium_driver.wait_until_element_clickable(Reports.ADD_REPORTS)

    def wait_for_add_report_to_load(self, is_add: BoolType = True) -> None:
        if is_add:
            self.selenium_driver.element_click(Reports.ADD_REPORTS)
        self.selenium_driver.wait_until_element_present(AddReports.REPORT_NAME)
        self.selenium_driver.wait_until_element_visible(AddReports.SELECTION_CRITERIA)
        self.selenium_driver.wait_until_element_visible(AddReports.INCLUDE)
        self.selenium_driver.wait_until_element_visible(AddReports.SELECT_DISPLAY_FIELD)
        self.selenium_driver.wait_until_element_visible(
            AddReports.SELECT_DISPLAY_FIELD_GROUP
        )
        self.selenium_driver.wait_until_element_clickable(AddReports.CANCEL)
        self.selenium_driver.wait_until_element_clickable(AddReports.SAVE)

    def wait_for_edit_report_to_load(self, report_name: StringType = "") -> None:
        if report_name:
            self.selenium_driver.wait_until_element_present(Reports.REPORT_NAME)
            self.wait_for_add_report_to_load()
