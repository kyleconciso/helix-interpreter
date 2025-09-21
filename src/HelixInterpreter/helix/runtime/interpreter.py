from antlr4.CommonTokenStream import CommonTokenStream
from antlr4 import InputStream
from antlr4.error.ErrorStrategy import BailErrorStrategy

from helix.core.environment_stack import EnvironmentStack
from helix.core.evaluator import Evaluator
from helix.grammar.HelixLexer import HelixLexer
from helix.grammar.HelixParser import HelixParser


class Interpreter:
    env_stack = EnvironmentStack()

    def __init__(self):
        self.evaluator = None
        self.parser = None

    def preprocess(self, filename:str):
        with open(filename) as f:
            try:
                input_stream = InputStream(f.read())
                lexer = HelixLexer(input_stream)
                token_stream = CommonTokenStream(lexer)
                self.parser = HelixParser(token_stream)
                self.parser._errHandler = BailErrorStrategy()
                self.parser.root()
            except Exception as e:
                f.close()
                raise(e)


    def run(self):
        self.parser.reset()
        self.parser._errHandler = BailErrorStrategy()
        self.evaluator = Evaluator(self)
        tree = self.parser.root()
        self.evaluator.visit(tree)

    def get_symbol_table(self):
        res = f'{"Identifier".ljust(20)} | {"Type".ljust(20)} | {"Value".ljust(20)} | {"Scope".ljust(20)}\n'
        for i, env in enumerate(self.env_stack.stack):
            for s in env.types.items():
                scope_name = "0 (Global)" if i == 0 else str(i)
                res += f'{s[0].ljust(20)} | {s[1].name.ljust(20)} | {(str(env.values.get(s[0])) or "None").ljust(20)} | {scope_name.ljust(20)}\n'

        return res
