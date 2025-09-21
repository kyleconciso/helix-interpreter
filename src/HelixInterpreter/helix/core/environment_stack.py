from helix.builtins.types import Types
from helix.core.environment import Environment


class EnvironmentStack():
    stack: list[Environment] =  list()

    def __init__(self, default_env=Environment()):
        self.stack.append(default_env)

    def push(self, env=Environment()):
        self.stack.append(env)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        return self.stack[len(self.stack)-1]

    def get(self, n: str):
        for i in range(len(self.stack), 0, -1):
            env = self.stack[i-1]
            # print(i, env, env.types)
            v = None
            try:
                v = env.get(n)
            except:
                pass
            if v is not None:
                return v

    def set(self, n, v):
        self.peek().set(n, v)

    def let(self, n, t: Types):
        self.peek().let(n, t)


