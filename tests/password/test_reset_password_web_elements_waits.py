import pytest
from pages.login_page import LoginPage
from pages.reset_password import ResetPassword
from base.selenium_driver import SeleniumDriver


@pytest.mark.password
class TestResetPasswordWebElementsWaits:

    def test_waits_for_reset_password_web_elements_load(
        self, selenium_driver: SeleniumDriver
    ) -> None:
        login_page = LoginPage(selenium_driver)
        login_page.open_orangehrm()
        reset_password = ResetPassword(selenium_driver)
        reset_password.wait_for_reset_password_to_load()

    def test_navigate_to_login_page(
            self, selenium_driver: SeleniumDriver
    ):
        reset_password = ResetPassword(selenium_driver)
        reset_password.selenium_driver.element_click(reset_password.CANCEL)
        login_page = LoginPage(selenium_driver)
        login_page.validate_login_page()
