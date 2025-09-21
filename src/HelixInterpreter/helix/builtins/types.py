from enum import Enum

class Types(Enum):
    INTEGER = 1
    DOUBLE = 2
    STRING = 3
    BOOL = 4

STRING_TYPE_MAP = {
    "integer": Types.INTEGER,
    "double": Types.DOUBLE,
    "string": Types.STRING,
    "boolean": Types.BOOL
}

CLASS_TYPE_MAP = {
    "int": Types.INTEGER,
    "float": Types.DOUBLE,
    "str": Types.STRING,
    "bool": Types.BOOL
}