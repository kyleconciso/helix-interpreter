from helix.builtins.types import Types, CLASS_TYPE_MAP

OPERATIONS = {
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
    (Types.INTEGER, '++', None): lambda a, b: a + 1,
    (Types.INTEGER, '--', None): lambda a, b: a - 1,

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
    (Types.DOUBLE, '++', None): lambda a, b: a + 1,
    (Types.DOUBLE, '--', None): lambda a, b: a - 1,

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
    (Types.STRING, '+', Types.INTEGER): lambda a, b: a + str(b),
    (Types.STRING, '*', Types.INTEGER): lambda a, b: a * b,
    (Types.STRING, '==', Types.INTEGER): lambda a, b: a == str(b),
    (Types.STRING, '!=', Types.INTEGER): lambda a, b: a != str(b),

    # INTEGER - STRING
    (Types.INTEGER, '+', Types.STRING): lambda a, b: str(a) + b,
    (Types.INTEGER, '==', Types.STRING): lambda a, b: str(a) == b,
    (Types.INTEGER, '!=', Types.STRING): lambda a, b: str(a) != b,

    # STRING - DOUBLE
    (Types.STRING, '+', Types.DOUBLE): lambda a, b: a + str(b),
    (Types.STRING, '==', Types.DOUBLE): lambda a, b: a == str(b),
    (Types.STRING, '!=', Types.DOUBLE): lambda a, b: a != str(b),

    # DOUBLE - STRING
    (Types.DOUBLE, '+', Types.STRING): lambda a, b: str(a) + b,
    (Types.DOUBLE, '==', Types.STRING): lambda a, b: str(a) == b,
    (Types.DOUBLE, '!=', Types.STRING): lambda a, b: str(a) != b,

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


def operate(left:any, operator:str, right:any):
    operation = OPERATIONS.get(
        (CLASS_TYPE_MAP.get(type(left).__name__),
         operator,
         CLASS_TYPE_MAP.get(type(right).__name__))
    )

    if not operation:
        raise TypeError(f'{type(left).__name__} {operator} {type(right).__name__} operation is not supported!')

    return operation(left, right)