import os
import sys
import re
from antlr4 import *
from helix.runtime import Interpreter

def get_removed_spaces(filename):
    with open(filename) as fl:
        res = re.sub(" ","",fl.read())
        with open("NOSPACES.txt", "w+") as fl2:
            fl2.write(res)

def run_helix_file(filename):
    if not os.path.isfile(filename):
        print(f"Error: File '{filename}' not found.")
        return

    get_removed_spaces(filename)
    interpreter = Interpreter()

    try:
        print("\n")
        interpreter.preprocess(filename)
    except Exception as e:
        print(e)
        print(f'\n(Helix Preprocessing) ERRORS FOUND!\n')
    else:
        print(f'(Helix Preprocessing) NO ERRORS FOUND.\n\n{"-"*100}\n')
        try:
            interpreter.run()
        except Exception as e:
            print(e)
            print(f'\n{"-" * 100}\n\n(Helix Interpreter) Code execution finished with errors.')
            print("Symbol table written to RES.SYM.txt.\n\n"+interpreter.get_symbol_table())
        else:
            symbol_table = interpreter.get_symbol_table()
            print(f'\n{"-" * 100}\n\n(Helix Interpreter) Code execution finished successfully.')
            print("Symbol table written to RES.SYM.txt.\n\n"+symbol_table)
            with open("RES_SYM.txt", "w+") as fl:
                fl.write(symbol_table)

def main(args):
    if len(args) != 1:
        print("Usage: python -m src.runtime.runner <path_to_helix_file>")
        sys.exit(1)

    helix_file = args[0]
    run_helix_file(helix_file)

if __name__ == "__main__":
    main(sys.argv[1:])
