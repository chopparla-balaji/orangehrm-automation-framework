from utils.type_checker import Locator, StringType, StringAnyDict, StringDict


class UiHelpers:

    @staticmethod
    def format_locator_text(locator: Locator, kwargs: StringDict) -> Locator:
        """Format locator with dynamic values."""
        return locator[0], locator[1].format(**kwargs)

    @staticmethod
    def format_string_value(string: StringType, kwargs: StringAnyDict) -> StringType:
        return string.format(**kwargs)
