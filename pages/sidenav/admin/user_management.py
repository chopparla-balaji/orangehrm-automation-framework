from typing import Final
from selenium.webdriver.common.by import By
from base.selenium_driver import SeleniumDriver
from pages.sidenav.admin.system_users import SystemUsers
from utils.ui_helpers import UiHelpers
from utils.type_checker import Locator, BoolType, StringDict
from utils.constants import (
    USER_NAME,
    PASSWORD,
    CONFIRM_PASSWORD,
    NAME,
    ROLE,
    STATUS,
    ADD_USER_FIELDS,
    EDIT_USER_FIELDS
)
from utils.page_validation_errors import PageValidationError


class UserManagement:

    USER_ROLE: Final[Locator] = (By.XPATH, "(//div[@tabIndex='0'])[1]/ancestor::div[2]")
    EMPLOYEE_NAME: Final[Locator] = (By.XPATH, "(//form/descendant::input)[1]")
    USERNAME: Final[Locator] = (By.XPATH, "(//form/descendant::input)[2]")
    STATUS: Final[Locator] = (By.XPATH, "(//div[@tabIndex='0'])[2]/ancestor::div[2]")
    PASSWORD: Final[Locator] = (
        By.XPATH,
        "(//input[@type='password' and @autocomplete='off'])[1]",
    )
    CONFIRM_PASSWORD: Final[Locator] = (
        By.XPATH,
        "(//input[@type='password' and @autocomplete='off'])[2]",
    )
    CANCEL: Final[Locator] = (By.XPATH, "//form/descendant::button[@type='button']")
    SAVE: Final[Locator] = (By.XPATH, "//form/descendant::button[@type='submit']")

    # Option Value
    OPT_VAL: Locator = (
        By.XPATH,
        "//span[normalize-space()='{option}']/parent::div[@role='option']",
    )

    # Edit User
    CHANGE_PASSWORD: Final[Locator] = (
        By.XPATH,
        "//input[@type='checkbox']/following::span[1]",
    )

    # Messages
    SUC_MSG_HEADING: Final[Locator] = (By.XPATH, "//p[normalize-space()='Success']")
    ADD_USER_MSG: Final[Locator] = (
        By.XPATH,
        "//p[normalize-space()='Successfully Saved']",
    )
    UPDATE_USER_MSG: Final[Locator] = (
        By.XPATH,
        "//p[normalize-space()='Successfully Updated']",
    )
    DELETE_USER_MSG: Final[Locator] = (
        By.XPATH,
        "//p[normalize-space()='Successfully Deleted']",
    )

    def __init__(self, selenium_driver: SeleniumDriver) -> None:
        self.selenium_driver = selenium_driver

    def wait_for_add_users_to_load(self, is_add: BoolType = True) -> None:
        if is_add:
            self.selenium_driver.element_click(SystemUsers.ADD_USER)
        self.selenium_driver.wait_until_element_present(self.USERNAME)
        self.selenium_driver.wait_until_element_visible(self.USER_ROLE)
        self.selenium_driver.wait_until_element_visible(self.STATUS)
        self.selenium_driver.wait_until_element_present(self.EMPLOYEE_NAME)
        if is_add:
            self.selenium_driver.wait_until_element_present(self.PASSWORD)
            self.selenium_driver.wait_until_element_present(self.CONFIRM_PASSWORD)
        self.selenium_driver.wait_until_element_clickable(self.CANCEL)
        self.selenium_driver.wait_until_element_clickable(self.SAVE)
        self.selenium_driver.validate_page_title()

    def add_user(self, user_details: StringDict) -> None:
        self.user_management(user_details)

    def update_user(
        self, user_details: StringDict, is_change_password: BoolType = False
    ) -> None:
        user_manage = SystemUsers(self.selenium_driver)
        user_manage.selenium_driver.window_scroll(1400)
        if USER_NAME in user_details:
            user_manage.selenium_driver.element_click(
                UiHelpers.format_locator_text(
                    user_manage.UPDATE_ACTION, {"username": user_details[USER_NAME]}
                )
            )
            self.wait_for_add_users_to_load(False)
            self.user_management(user_details, False, is_change_password)
        else:
            raise KeyError(
                UiHelpers.format_string_value(
                    PageValidationError.MISSING_REQUIRED_FIELDS, {"fields": "username"}
                )
            )

    def user_management(
        self,
        manage_user_details: StringDict,
        is_add: BoolType = True,
        is_change_password: BoolType = False,
    ) -> None:
        user_manage = SystemUsers(self.selenium_driver)
        if all(
            key in manage_user_details
            for key in (
                ADD_USER_FIELDS if is_add or (not is_add and is_change_password) else EDIT_USER_FIELDS
            )
        ):
            self.selenium_driver.element_click(self.USER_ROLE)
            self.selenium_driver.select_option_element(
                self.OPT_VAL, manage_user_details[ROLE], 40
            )
            self.selenium_driver.send_keys(
                self.EMPLOYEE_NAME, manage_user_details[NAME]
            )
            self.selenium_driver.select_option_element(
                self.OPT_VAL, manage_user_details[NAME], 40
            )
            self.selenium_driver.element_click(self.STATUS)
            self.selenium_driver.select_option_element(
                self.OPT_VAL, manage_user_details[STATUS], 40
            )
            self.selenium_driver.send_keys(
                self.USERNAME, manage_user_details[USER_NAME]
            )
            if is_add or is_change_password:
                if is_change_password:
                    self.selenium_driver.wait_until_element_visible(self.PASSWORD)
                    self.selenium_driver.wait_until_element_visible(
                        self.CONFIRM_PASSWORD
                    )
                self.selenium_driver.send_keys(
                    self.PASSWORD, manage_user_details[PASSWORD]
                )
                self.selenium_driver.send_keys(
                    self.CONFIRM_PASSWORD, manage_user_details[CONFIRM_PASSWORD]
                )
            self.selenium_driver.element_click(self.SAVE)
            self.selenium_driver.wait_until_element_visible(self.SUC_MSG_HEADING, 40)
            if is_add:
                self.selenium_driver.wait_until_element_visible(self.ADD_USER_MSG, 40)
            else:
                self.selenium_driver.wait_until_element_visible(
                    self.UPDATE_USER_MSG, 40
                )
            user_manage.wait_for_system_user_to_load()
            user_manage.selenium_driver.window_scroll(1400)
            self.selenium_driver.wait_until_element_present(
                UiHelpers.format_locator_text(
                    user_manage.DELETE_ACTION,
                    {"username": manage_user_details[USER_NAME]},
                )
            )
            self.selenium_driver.wait_until_element_present(
                UiHelpers.format_locator_text(
                    user_manage.UPDATE_ACTION,
                    {"username": manage_user_details[USER_NAME]},
                )
            )
        else:
            missing_fields = [key for key in ADD_USER_FIELDS if key not in manage_user_details]
            raise KeyError(
                UiHelpers.format_string_value(
                    PageValidationError.MISSING_REQUIRED_FIELDS,
                    {"fields": missing_fields},
                )
            )
