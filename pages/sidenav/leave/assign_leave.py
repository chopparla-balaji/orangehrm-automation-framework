from typing import Final
from utils.type_checker import Locator, BoolType
from selenium.webdriver.common.by import By
from base.selenium_driver import SeleniumDriver


class LeaveList:

    FROM_DATE: Final[Locator] = (By.XPATH, "(//form/descendant::input)[1]")
    TO_DATE: Final[Locator] = (By.XPATH, "(//form/descendant::input)[2]")
    SHOW_LEAVE_WITH_STATUS: Final[Locator] = (
        By.XPATH,
        "(//div[@tabIndex='0'])[1]/ancestor::div[2]",
    )
    LEAVE_TYPE: Final[Locator] = (
        By.XPATH,
        "(//div[@tabIndex='0'])[2]/ancestor::div[2]",
    )
    EMPLOYEE_NAME: Final[Locator] = (By.XPATH, "(//form/descendant::input)[3]")
    SEARCH_LEAVE: Final[Locator] = (
        By.XPATH,
        "//form/descendant::button[@type='submit']",
    )


class AssignLeave:

    ASSIGN_LEAVE_HEADER: Final[Locator] = (
        By.XPATH,
        "//header/descendant::nav[1]/descendant::ul[1]/descendant::li[7]",
    )
    EMPLOYEE_NAME: Final[Locator] = (By.XPATH, "(//form/descendant::input)[1]")
    LEAVE_TYPE: Final[Locator] = (
        By.XPATH,
        "(//div[@tabIndex='0'])[1]/ancestor::div[2]",
    )
    FROM_DATE: Final[Locator] = (By.XPATH, "(//form/descendant::input)[2]")
    TO_DATE: Final[Locator] = (By.XPATH, "(//form/descendant::input)[3]")
    COMMENTS: Final[Locator] = (By.TAG_NAME, "textarea")
    ASSIGN_LEAVE: Final[Locator] = (
        By.XPATH,
        "//form/descendant::button[@type='submit']",
    )

    def __init__(self, selenium_driver: SeleniumDriver) -> None:
        self.selenium_driver = selenium_driver

    def wait_for_assign_leave_to_load(self, is_landing: BoolType = True) -> None:
        if is_landing:
            self.selenium_driver.element_click(self.ASSIGN_LEAVE_HEADER)
        self.selenium_driver.wait_until_element_present(self.EMPLOYEE_NAME)
        self.selenium_driver.wait_until_element_visible(self.LEAVE_TYPE)
        self.selenium_driver.wait_until_element_present(self.FROM_DATE)
        self.selenium_driver.wait_until_element_present(self.TO_DATE)
        self.selenium_driver.wait_until_element_present(self.COMMENTS)
        self.selenium_driver.wait_until_element_clickable(self.ASSIGN_LEAVE)

    def wait_for_leave_list_to_load(self) -> None:
        self.selenium_driver.wait_until_element_present(LeaveList.FROM_DATE)
        self.selenium_driver.wait_until_element_present(LeaveList.TO_DATE)
        self.selenium_driver.wait_until_element_visible(
            LeaveList.SHOW_LEAVE_WITH_STATUS
        )
        self.selenium_driver.wait_until_element_visible(LeaveList.LEAVE_TYPE)
        self.selenium_driver.wait_until_element_present(LeaveList.EMPLOYEE_NAME)
        self.selenium_driver.wait_until_element_clickable(LeaveList.SEARCH_LEAVE)
