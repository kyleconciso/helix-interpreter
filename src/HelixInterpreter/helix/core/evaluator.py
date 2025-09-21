from helix.grammar.HelixParser import HelixParser
from helix.grammar.HelixVisitor import HelixVisitor
from helix.builtins.stdlib import stdlib_map
from helix.core.operations import operate
from helix.core.comparisons import compare
from helix.builtins.types import STRING_TYPE_MAP
from helix.core.helpers import *



class Evaluator(HelixVisitor):
    def __init__(self, interpreter):
        self.interpreter = interpreter

    def visitRoot(self, ctx:HelixParser.RootContext):
        self.visitChildren(ctx)
        # print(self.interpreter.env_stack.peek().types)
        # print(self.interpreter.env_stack.peek().values)

    def visitInnerBlockStatement(self, ctx:HelixParser.InnerBlockStatementContext):
        self.interpreter.env_stack.push()
        self.visitChildren(ctx)
        self.interpreter.env_stack.pop()

    def visitForStatement(self, ctx:HelixParser.ForStatementContext):
        self.interpreter.env_stack.push()
        for c in ctx.letSetStatement():
            self.visit(c)
        while self.visit(ctx.binaryExpression()):
            self.visit(ctx.innerBlockStatement())
            for c in ctx.updateStatement():
                self.visit(c)
        self.interpreter.env_stack.pop()

    def visitWhileStatement(self, ctx:HelixParser.WhileStatementContext):
        self.interpreter.env_stack.push()
        while self.visit(ctx.binaryExpression()):
            self.visitChildren(ctx)
        self.interpreter.env_stack.pop()


    def visitLetSetStatement(self, ctx:HelixParser.LetSetStatementContext):
        identifier = ctx.IDENTIFIER().getText()
        type_name = ctx.TYPENAME().getText()
        if ctx.binaryExpression():
            result = self.visitChildren(ctx)
            self.interpreter.env_stack.let(identifier, STRING_TYPE_MAP.get(type_name))
            self.interpreter.env_stack.set(identifier, result)


    def visitLetStatement(self, ctx:HelixParser.LetStatementContext):
        identifier = ctx.IDENTIFIER().getText()
        type_name = ctx.TYPENAME().getText()
        self.interpreter.env_stack.let(identifier, STRING_TYPE_MAP.get(type_name))

    def visitSetStatement(self, ctx:HelixParser.SetStatementContext):
        identifier = ctx.IDENTIFIER().getText()
        if ctx.binaryExpression():
            result = self.visitChildren(ctx)
            self.interpreter.env_stack.set(identifier, result)

    def visitUpdateStatement(self, ctx:HelixParser.UpdateStatementContext):
        identifier = ctx.IDENTIFIER(0).getText()
        value = self.interpreter.env_stack.get(identifier)
        self.interpreter.env_stack.set(identifier,
            operate(
                value,
                (ctx.UPDATER()).getText(),
            None)
        )

    def visitBinaryExpression(self, ctx:HelixParser.BinaryExpressionContext):
        accumulator = self.visit(ctx.expression(0))
        if ctx.getChildCount()==1:
            return accumulator

        for i in range (1,len(ctx.expression())):
            c = ctx.expression(i)
            result = self.visit(c)
            accumulator = (
                compare(
                    accumulator,
                    ctx.COMPARISON(0).getText(),
                    result)
            )
        return accumulator

    def visitExpression(self, ctx:HelixParser.ExpressionContext):
        accumulator = self.visit(ctx.term(0))
        if ctx.getChildCount()==1:
            return accumulator

        for i in range (1,len(ctx.term())):
            c = ctx.term(i)
            result = self.visit(c)
            accumulator = (
                operate(
                    accumulator,
                    ((ctx.PLUS(0) or ctx.MINUS(0)).getText()),
                    result)
            )
        return accumulator

    def visitTerm(self, ctx:HelixParser.TermContext):
        accumulator = self.visit(ctx.factor(0))
        if ctx.getChildCount()==1:
            return accumulator

        for i in range (1,len(ctx.factor())):
            c = ctx.factor(i)
            result = self.visit(c)
            accumulator = (
                operate(
                    accumulator,
                    ((ctx.TIMES(0) or ctx.DIVIDE(0)).getText()),
                    result)
            )
        return accumulator


    def visitFactor(self, ctx:HelixParser.FactorContext):
        if ctx.expression():
            return self.visit(ctx.expression())
        if ctx.binaryExpression():
            return self.visit(ctx.binaryExpression())
        if ctx.IDENTIFIER():
            return self.interpreter.env_stack.get(ctx.IDENTIFIER().getText())
        if ctx.LITERAL():
            return parse_literal(ctx.LITERAL().getText())


    def visitShiftStatement(self, ctx:HelixParser.ShiftStatementContext):
        identifier = ctx.IDENTIFIER().getText()
        result = self.visitChildren(ctx)
        if stdlib_map[identifier]:
            stdlib_map[identifier](result)

    def visitIfStatement(self, ctx:HelixParser.IfStatementContext):
        if self.visit(ctx.binaryExpression()):
            self.visit(ctx.innerBlockStatement())
            return

        for i in range(1, len(ctx.elifStatement())):
            c = ctx.elifStatement(i)
            result = self.visit(c)
            if result:
                return

        if ctx.elseStatement():
            self.visit(ctx.elseStatement())

    def visitElifStatement(self, ctx:HelixParser.ElifStatementContext):
        if self.visit(ctx.binaryExpression()):
            self.visit(ctx.innerBlockStatement())
            return True