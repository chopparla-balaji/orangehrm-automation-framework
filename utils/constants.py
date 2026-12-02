from utils.type_checker import StringType, IntType
from typing import Final

# Arguments [Browser factory]

WINDOW_SIZE: Final[StringType] = "--window-size=1920,1080"
DISABLE_NOTIFICATIONS: Final[StringType] = "--disable-notifications"
HEADLESS: Final[StringType] = "--headless"
HEADLESS_NEW: Final[StringType] = "--headless=new"
NO_SANDBOX: Final[StringType] = "--no-sandbox"
DISABLE_DEV_SHM_USAGE: Final[StringType] = "--disable-dev-shm-usage"

# Command Line Arguments [conftest]

BROWSER_TYPE_CL: StringType = "--browser_type"

BROWSER: StringType = "browser"
STORE: StringType = "store"

# Strings [Browser factory]

CHROME: StringType = "chrome"
FIREFOX: StringType = "firefox"
EDGE: StringType = "edge"

# Select [Base]

VISIBLE_TEXT: StringType = "visible_text"
VALUE: StringType = "value"
INDEX: StringType = "index"

# Timeouts [Base]

IMPLICIT_WAIT: IntType = 10
EXPLICIT_WAIT: IntType = 20

# Credentials

ADMIN_USERNAME: StringType = "Admin"
ADMIN_PASSWORD: StringType = "admin123"

# App Url

ORANGE_HRM_URL: StringType = (
    "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
)

# pages

USER_NAME: StringType = "username"
PASSWORD: StringType = "password"
ROLE: StringType = "role"
STATUS: StringType = "status"
NAME: StringType = "name"
CONFIRM_PASSWORD: StringType = "confirm_password"

ADD_USER_FIELDS: Final[list[StringType]] = [
    "role",
    "name",
    "status",
    "username",
    "password",
    "confirm_password",
]

EDIT_USER_FIELDS: Final[list[StringType]] = ["role", "name", "status", "username"]