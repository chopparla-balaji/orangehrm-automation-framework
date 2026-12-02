# OrangeHRM Automation Framework

Enterprise-grade test automation framework built with Selenium 4, Page Object Model (POM) architecture, and CI/CD integration — designed to automate real-world HR workflows.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?style=flat-square&logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-latest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-CI%2FCD-D24939?style=flat-square&logo=jenkins&logoColor=white)
![Allure](https://img.shields.io/badge/Allure-Reports-orange?style=flat-square&logo=qase&logoColor=white)

---

## Table of Contents

- [Key Features](#key-features)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Framework Architecture](#framework-architecture)
- [Setup](#setup)
- [Running Tests](#running-tests)
- [CI/CD](#cicd)
---
## Key Features

- **POM Architecture** - Modular and maintainable page objects.
- **Cross-Browser Testing** - Chrome, Firefox, and Edge support.
- **Explicit Waits** - Reliable synchronization with dynamic elements.
- **Multi-language Support** - Attribute-based XPath locators.
- **Reusable Components** - Centralized browser management and UI utilities.
- **Pytest Framework** - Fixture-based test execution and management.
- **Type Checking** - Improved code reliability and validation.
- **Allure Reporting** - Detailed test execution reports.
- **CI/CD Integration** - Jenkins-based CI/CD pipeline for automated test execution and reporting.

---

## Prerequisites

- **Python 3.11+**
- **Git**
- **pip** (Python package manager)
- **Web Browser:** Chrome, Firefox, or Edge

---

## Project Structure

```
orangehrm-automation-framework/
├── base/                 # Driver abstraction and implementation
│   ├── __init__.py
│   ├── base_driver.py    # Abstract class with common methods
│   └── selenium_driver.py # Concrete implementation
├── pages/                # Page Objects (final + type checked)
│   ├── __init__.py
│   ├── login_page.py
│   ├── dashboard.py
│   ├── change_password.py
│   ├── reset_password.py
│   ├── user_menu.py
│   ├── sidenav_page.py
│   └── sidenav/
│       ├── __init__.py
│       ├── admin/, claim.py, performance.py, recruitment.py, time_sheet.py
│       └── leave/, my_info/, pim/  (each with __init__.py)
├── tests/                # Test modules organized by HR functionality
│   ├── __init__.py
│   ├── test_sample.py
│   └── admin/, claim/, leave/, my_info/, password/, performance/, pim/, recruitment/, time_sheet/  (each with __init__.py)
├── utils/                # Utilities
│   ├── __init__.py
│   ├── browser_factory.py # Browser initialization
│   ├── constants.py
│   ├── page_titles.py
│   ├── page_validation_errors.py
│   ├── testdata.py
│   ├── type_checker.py
│   ├── shared_resources.py
│   └── ui_helpers.py
├── requirements.txt
├── conftest.py           # CLI options, selenium_driver, login_in, log_out fixtures
├── pytest.ini            # Pytest configuration
├── README.md
├── .flake8               # Flake8 config (max-line-length = 88, matches black)
├── .gitignore
└── .env.example
```

---

## Framework Architecture

### **1. Driver Abstraction**

Uses an abstract base class to define a common interface for browser operations.
```
class BaseDriver(ABC):

    @abstractmethod
    def find_element(self, locator: Locator) -> WebElement: ...

    @abstractmethod
    def send_keys(self, locator: Locator,
                  value: StringType | IntType) -> None: ...
        
    @abstractmethod
    def wait_until_element_clickable(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None: ...

```
### **2. Selenium Driver Implementation**

Implements the abstract driver methods using Selenium WebDriver

```
class SeleniumDriver(BaseDriver):

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def find_element(self, locator: Locator) -> WebElement:
        self.implicit_wait()
        return self.driver.find_element(*locator)
        
    def send_keys(self, locator: Locator, value: StringType | IntType) -> None:
        web_element = self.find_element(locator)
        web_element.clear()
        web_element.send_keys(str(value))
        
    def wait_until_element_clickable(
        self, locator: Locator, timeout: IntType = EXPLICIT_WAIT
    ) -> None:
        self.web_driver_wait(ec.element_to_be_clickable(locator), timeout)
```
### **3. Centralized Type Definitions & Locator Management**
Defines reusable type aliases centrally and imports them across Page Object classes for consistent locator definitions.

Shared Type Definition — utils/type_checker.py

```
   IntType: TypeAlias = int

   StringType: TypeAlias = str

   BoolType: TypeAlias = bool
   
   Locator: TypeAlias = tuple[str, str]
```
Page Object Usage — pages
```
  EMPLOYEE_ID: Final[Locator] = (By.XPATH, "(//form/descendant::input)[5]")
        
  EMPLOYMENT_STATUS: Final[Locator] = (
        By.XPATH,
        "(//div[@tabIndex='0'])[1]/ancestor::div[2]",
    )

  DELETE_ACTION: Locator = (
        By.XPATH,
        "//div[normalize-space()='{username}']/following::button[@type='button'][1]",
    )
```
### **4. Page Object Implementation**
Uses reusable page classes and type-annotated methods to manage page interactions.

```
    def __init__(self, selenium_driver: SeleniumDriver) -> None:
        self.selenium_driver = selenium_driver

    def wait_for_reset_password_to_load(self, is_landing_page: BoolType = True) -> None:
        login_page = LoginPage(self.selenium_driver)
        if is_landing_page:
            login_page.selenium_driver.element_click(
                login_page.FORGOT_YOUR_PASSWORD)
        self.selenium_driver.wait_until_element_present(self.USERNAME)
        self.selenium_driver.wait_until_element_clickable(self.CANCEL)
        self.selenium_driver.wait_until_element_clickable(self.RESET_PASSWORD)
```
---

## Setup

### **1. Clone Repository & Install Dependencies**

```bash
git clone https://github.com/chopparla-balaji/orangehrm-automation-framework
cd orangehrm-automation-framework

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## Running Tests

### **Browser Execution (Sequential)**

```bash
# Run all tests
python -m pytest tests/ --browser_type chrome -v

# Run specific test
python -m pytest tests/admin/test_admin_web_elements_waits.py --browser_type chrome -v

# Generate HTML report
python -m pytest tests/ --browser_type chrome --html=report.html
```

### **CLI Arguments**

| Argument         | Values | Default | Purpose |
|------------------|--------|---------|---------|
| `--browser_type` | `chrome`, `firefox`, `edge` | `firefox` | Browser used for test execution |
---
### Allure Reports

```bash
# Generate test results
python -m pytest tests/ --browser_type chrome --alluredir=allure-results --clean-alluredir

# View the report
allure serve allure-results

```
---

## CI/CD

The CI/CD pipeline is maintained separately to ensure a clear separation of concerns between the automation framework and pipeline configuration.

**Deployment Repository:** [orangehrm-automation-deployment](https://github.com/chopparla-balaji/orangehrm-automation-deployment)

The Jenkins pipeline automates dependency installation and Selenium test execution.

---
