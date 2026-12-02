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

BROWSER_TYPE_CL: Final[StringType] = "--browser_type"

BROWSER: Final[StringType] = "browser"
STORE: Final[StringType] = "store"

# Strings [Browser factory]

CHROME: Final[StringType] = "chrome"
FIREFOX: Final[StringType] = "firefox"
EDGE: Final[StringType] = "edge"

# Select [Base]

VISIBLE_TEXT: Final[StringType] = "visible_text"
VALUE: Final[StringType] = "value"
INDEX: Final[StringType] = "index"

# Timeouts [Base]

IMPLICIT_WAIT: Final[IntType] = 10
EXPLICIT_WAIT: Final[IntType] = 20

# Credentials

ADMIN_USERNAME: Final[StringType] = "Admin"
ADMIN_PASSWORD: Final[StringType] = "admin123"

# App Url

ORANGE_HRM_URL: Final[StringType] = (
    "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
)

# pages

USER_NAME: Final[StringType] = "username"
PASSWORD: Final[StringType] = "password"
ROLE: Final[StringType] = "role"
STATUS: Final[StringType] = "status"
NAME: Final[StringType] = "name"
CONFIRM_PASSWORD: Final[StringType] = "confirm_password"

ADD_USER_FIELDS: Final[list[StringType]] = [
    "role",
    "name",
    "status",
    "username",
    "password",
    "confirm_password",
]

EDIT_USER_FIELDS: Final[list[StringType]] = ["role", "name", "status", "username"]