import pytest
from pages.change_password import ChangePassword
from base.selenium_driver import SeleniumDriver


@pytest.mark.password
class TestChangePasswordWebElementsWaits:

    def test_login(self, login_in: None) -> None: ...

    def test_waits_for_change_password_web_elements_load(
        self, selenium_driver: SeleniumDriver
    ) -> None:
        change_password = ChangePassword(selenium_driver)
        change_password.wait_for_change_password_to_load()

    def test_logout(self, log_out: None) -> None: ...
