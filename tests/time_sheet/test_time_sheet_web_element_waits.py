import pytest
from pages.sidenav_page import SideNav
from pages.sidenav.time_sheet import ManageTime
from base.selenium_driver import SeleniumDriver


@pytest.mark.time_sheet
class TestTimeSheetWebElementWaits:

    def test_login(self, login_in: None) -> None: ...

    def test_waits_for_time_sheet_web_elements_to_load(
        self, selenium_driver: SeleniumDriver
    ) -> None:
        manage_time = ManageTime(selenium_driver)
        manage_time.selenium_driver.element_click(SideNav.TIME)
        manage_time.wait_for_time_sheet_to_load()
        manage_time.wait_for_employee_attendance_rec_to_load()
        manage_time.wait_for_employee_reports_to_load()
        manage_time.wait_for_customers_to_load()

    def test_logout(self, log_out: None) -> None: ...
