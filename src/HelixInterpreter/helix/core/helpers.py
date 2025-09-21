import re

from helix.builtins.types import Types, CLASS_TYPE_MAP

# STRING: '"'[a-zA-Z 0-9]*'"';
# DOUBLE: [0-9]+[.][0-9]+;
# INT: [0-9]+ ;

def parse_literal(literal:str) -> (Types, str | float | int):
    if re.fullmatch(r'true|false', literal):
        return bool(literal)
    if re.fullmatch(r'"[^"\r\n]*"', literal):
        res = re.search(r'\"(.*)\"', literal)
        return (res and res.group(1)) or ""
    elif re.fullmatch(r'[0-9]+[.][0-9]+', literal):
        return float(literal) # Python's float has double precision
    else:
        return int(literal)