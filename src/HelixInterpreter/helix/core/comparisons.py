from helix.builtins.types import Types, CLASS_TYPE_MAP

COMPARISONS = {
    # INTEGER
    (Types.INTEGER, '+', Types.INTEGER): lambda a, b: a + b,
    (Types.INTEGER, '-', Types.INTEGER): lambda a, b: a - b,
    (Types.INTEGER, '*', Types.INTEGER): lambda a, b: a * b,
    (Types.INTEGER, '/', Types.INTEGER): lambda a, b: a / b,
    (Types.INTEGER, '>', Types.INTEGER): lambda a, b: a > b,
    (Types.INTEGER, '>=', Types.INTEGER): lambda a, b: a >= b,
    (Types.INTEGER, '<', Types.INTEGER): lambda a, b: a < b,
    (Types.INTEGER, '<=', Types.INTEGER): lambda a, b: a <= b,
    (Types.INTEGER, '==', Types.INTEGER): lambda a, b: a == b,
    (Types.INTEGER, '!=', Types.INTEGER): lambda a, b: a != b,

    # DOUBLE
    (Types.DOUBLE, '+', Types.DOUBLE): lambda a, b: a + b,
    (Types.DOUBLE, '-', Types.DOUBLE): lambda a, b: a - b,
    (Types.DOUBLE, '*', Types.DOUBLE): lambda a, b: a * b,
    (Types.DOUBLE, '/', Types.DOUBLE): lambda a, b: a / b,
    (Types.DOUBLE, '>', Types.DOUBLE): lambda a, b: a > b,
    (Types.DOUBLE, '>=', Types.DOUBLE): lambda a, b: a >= b,
    (Types.DOUBLE, '<', Types.DOUBLE): lambda a, b: a < b,
    (Types.DOUBLE, '<=', Types.DOUBLE): lambda a, b: a <= b,
    (Types.DOUBLE, '==', Types.DOUBLE): lambda a, b: a == b,
    (Types.DOUBLE, '!=', Types.DOUBLE): lambda a, b: a != b,

    # INTEGER - DOUBLE
    (Types.INTEGER, '+', Types.DOUBLE): lambda a, b: a + b,
    (Types.INTEGER, '-', Types.DOUBLE): lambda a, b: a - b,
    (Types.INTEGER, '*', Types.DOUBLE): lambda a, b: a * b,
    (Types.INTEGER, '/', Types.DOUBLE): lambda a, b: a / b,
    (Types.INTEGER, '>', Types.DOUBLE): lambda a, b: a > b,
    (Types.INTEGER, '>=', Types.DOUBLE): lambda a, b: a >= b,
    (Types.INTEGER, '<', Types.DOUBLE): lambda a, b: a < b,
    (Types.INTEGER, '<=', Types.DOUBLE): lambda a, b: a <= b,
    (Types.INTEGER, '==', Types.DOUBLE): lambda a, b: a == b,
    (Types.INTEGER, '!=', Types.DOUBLE): lambda a, b: a != b,

    # DOUBLE - INTEGER
    (Types.DOUBLE, '+', Types.INTEGER): lambda a, b: a + b,
    (Types.DOUBLE, '-', Types.INTEGER): lambda a, b: a - b,
    (Types.DOUBLE, '*', Types.INTEGER): lambda a, b: a * b,
    (Types.DOUBLE, '/', Types.INTEGER): lambda a, b: a / b,
    (Types.DOUBLE, '>', Types.INTEGER): lambda a, b: a > b,
    (Types.DOUBLE, '>=', Types.INTEGER): lambda a, b: a >= b,
    (Types.DOUBLE, '<', Types.INTEGER): lambda a, b: a < b,
    (Types.DOUBLE, '<=', Types.INTEGER): lambda a, b: a <= b,
    (Types.DOUBLE, '==', Types.INTEGER): lambda a, b: a == b,
    (Types.DOUBLE, '!=', Types.INTEGER): lambda a, b: a != b,

    # STRING
    (Types.STRING, '+', Types.STRING): lambda a, b: a + b,
    (Types.STRING, '==', Types.STRING): lambda a, b: a == b,
    (Types.STRING, '!=', Types.STRING): lambda a, b: a != b,

    # STRING - INTEGER
    (Types.STRING, '==', Types.INTEGER): lambda a, b: a == str(b),
    (Types.STRING, '!=', Types.INTEGER): lambda a, b: a != str(b),

    # INTEGER - STRING
    (Types.INTEGER, '==', Types.STRING): lambda a, b: str(a) == b,
    (Types.INTEGER, '!=', Types.STRING): lambda a, b: str(a) != b,

    # BOOL
    (Types.BOOL, '==', Types.BOOL): lambda a, b: a == b,
    (Types.BOOL, '!=', Types.BOOL): lambda a, b: a != b,
    (Types.BOOL, 'and', Types.BOOL): lambda a, b: a and b,
    (Types.BOOL, 'or', Types.BOOL): lambda a, b: a or b,

    # BOOL - INTEGER
    (Types.BOOL, '==', Types.INTEGER): lambda a, b: int(a) == b,
    (Types.BOOL, '!=', Types.INTEGER): lambda a, b: int(a) != b,

    # INTEGER - BOOL
    (Types.INTEGER, '==', Types.BOOL): lambda a, b: a == int(b),
    (Types.INTEGER, '!=', Types.BOOL): lambda a, b: a != int(b),
}


def compare(left: any, operator: str, right: any):
    operation = COMPARISONS.get(
        (CLASS_TYPE_MAP.get(type(left).__name__),
         operator,
         CLASS_TYPE_MAP.get(type(right).__name__))
    )
    if not operation:
        raise TypeError(f'{type(left).__name__} {operator} {type(right).__name__} comparison is not supported!')

    return operation(left, right)