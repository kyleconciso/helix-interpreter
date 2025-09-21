import re

def std_output(*args):
    arg0 = str(args[0]) or ""
    print(re.sub(r'\\n',"\n", arg0))

stdlib_map = {
    "output": std_output
}