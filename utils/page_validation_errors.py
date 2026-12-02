from utils.type_checker import StringType


class PageValidationError:

    PAGE_TITLE_MISMATCH: StringType = "Page title mismatch."
    EMPTY_SEARCH_RESULT: StringType = "No search results"
    MISSING_REQUIRED_FIELDS: StringType = "Missing required fields: {fields}"
