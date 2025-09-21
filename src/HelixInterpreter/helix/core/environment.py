from antlr4.tree.Tree import TerminalNodeImpl

from helix.builtins.types import Types


class Environment:
    def __init__(self):
        self.types = dict()
        self.values = dict()

    def let(self, n:str, t:Types):
        self.types[n] = t

    def set(self, n:str, v: str | int | float | bool):
        self.values[n] = v

    def get(self, n:str) -> str | int | float | bool:
        return self.values[n]

    def is_a(self, n:str):
        return self.types[n]