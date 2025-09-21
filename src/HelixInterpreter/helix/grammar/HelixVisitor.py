# Generated from ./helix/grammar/Helix.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .HelixParser import HelixParser
else:
    from HelixParser import HelixParser

# This class defines a complete generic visitor for a parse tree produced by HelixParser.

class HelixVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by HelixParser#program.
    def visitProgram(self, ctx:HelixParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#root.
    def visitRoot(self, ctx:HelixParser.RootContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#statement.
    def visitStatement(self, ctx:HelixParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#letSetStatement.
    def visitLetSetStatement(self, ctx:HelixParser.LetSetStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#letStatement.
    def visitLetStatement(self, ctx:HelixParser.LetStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#setStatement.
    def visitSetStatement(self, ctx:HelixParser.SetStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#shiftStatement.
    def visitShiftStatement(self, ctx:HelixParser.ShiftStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#updateStatement.
    def visitUpdateStatement(self, ctx:HelixParser.UpdateStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#forStatement.
    def visitForStatement(self, ctx:HelixParser.ForStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#whileStatement.
    def visitWhileStatement(self, ctx:HelixParser.WhileStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#ifStatement.
    def visitIfStatement(self, ctx:HelixParser.IfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#elifStatement.
    def visitElifStatement(self, ctx:HelixParser.ElifStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#elseStatement.
    def visitElseStatement(self, ctx:HelixParser.ElseStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#innerBlockStatement.
    def visitInnerBlockStatement(self, ctx:HelixParser.InnerBlockStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#binaryExpression.
    def visitBinaryExpression(self, ctx:HelixParser.BinaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#expression.
    def visitExpression(self, ctx:HelixParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#term.
    def visitTerm(self, ctx:HelixParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by HelixParser#factor.
    def visitFactor(self, ctx:HelixParser.FactorContext):
        return self.visitChildren(ctx)



del HelixParser