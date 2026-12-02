from typing import TypeAlias, Any

IntType: TypeAlias = int

StringType: TypeAlias = str

BoolType: TypeAlias = bool

Locator: TypeAlias = tuple[StringType, StringType]

StringDict: TypeAlias = dict[StringType, StringType]

StringAnyDict: TypeAlias = dict[StringType, Any]

ADD_USER: list[StringType] = [
    "role",
    "name",
    "status",
    "username",
    "password",
    "confirm_password",
]

EDIT_USER: list[StringType] = ["role", "name", "status", "username"]
