from typing import Final
from utils.type_checker import StringType


class PageValidationError:

    PAGE_TITLE_MISMATCH: Final[StringType] = "Page title mismatch."
    EMPTY_SEARCH_RESULT: Final[StringType] = "No search results"
    MISSING_REQUIRED_FIELDS: Final[StringType] = "Missing required fields: {fields}"
