import pytest
from pages.sidenav_page import SideNav
from pages.sidenav.performance import EmployeePerformance
from base.selenium_driver import SeleniumDriver


@pytest.mark.performance
class TestPerformanceWebElementWaits:

    def test_login(self, login_in: None) -> None: ...

    def test_waits_for_performance_web_elements_load(
        self, selenium_driver: SeleniumDriver
    ) -> None:
        employee_performance = EmployeePerformance(selenium_driver)
        employee_performance.selenium_driver.element_click(SideNav.PERFORMANCE)
        employee_performance.wait_for_employee_reviewers_to_load()
        employee_performance.wait_for_employee_trackers_to_load()
        employee_performance.wait_for_employee_reviewers_to_load()

    def test_logout(self, log_out: None) -> None: ...
