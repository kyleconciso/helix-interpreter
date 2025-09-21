# Generated from ./helix/grammar/Helix.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .HelixParser import HelixParser
else:
    from HelixParser import HelixParser

# This class defines a complete listener for a parse tree produced by HelixParser.
class HelixListener(ParseTreeListener):

    # Enter a parse tree produced by HelixParser#program.
    def enterProgram(self, ctx:HelixParser.ProgramContext):
        pass

    # Exit a parse tree produced by HelixParser#program.
    def exitProgram(self, ctx:HelixParser.ProgramContext):
        pass


    # Enter a parse tree produced by HelixParser#root.
    def enterRoot(self, ctx:HelixParser.RootContext):
        pass

    # Exit a parse tree produced by HelixParser#root.
    def exitRoot(self, ctx:HelixParser.RootContext):
        pass


    # Enter a parse tree produced by HelixParser#statement.
    def enterStatement(self, ctx:HelixParser.StatementContext):
        pass

    # Exit a parse tree produced by HelixParser#statement.
    def exitStatement(self, ctx:HelixParser.StatementContext):
        pass


    # Enter a parse tree produced by HelixParser#letSetStatement.
    def enterLetSetStatement(self, ctx:HelixParser.LetSetStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#letSetStatement.
    def exitLetSetStatement(self, ctx:HelixParser.LetSetStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#letStatement.
    def enterLetStatement(self, ctx:HelixParser.LetStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#letStatement.
    def exitLetStatement(self, ctx:HelixParser.LetStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#setStatement.
    def enterSetStatement(self, ctx:HelixParser.SetStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#setStatement.
    def exitSetStatement(self, ctx:HelixParser.SetStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#shiftStatement.
    def enterShiftStatement(self, ctx:HelixParser.ShiftStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#shiftStatement.
    def exitShiftStatement(self, ctx:HelixParser.ShiftStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#updateStatement.
    def enterUpdateStatement(self, ctx:HelixParser.UpdateStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#updateStatement.
    def exitUpdateStatement(self, ctx:HelixParser.UpdateStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#forStatement.
    def enterForStatement(self, ctx:HelixParser.ForStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#forStatement.
    def exitForStatement(self, ctx:HelixParser.ForStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#whileStatement.
    def enterWhileStatement(self, ctx:HelixParser.WhileStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#whileStatement.
    def exitWhileStatement(self, ctx:HelixParser.WhileStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#ifStatement.
    def enterIfStatement(self, ctx:HelixParser.IfStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#ifStatement.
    def exitIfStatement(self, ctx:HelixParser.IfStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#elifStatement.
    def enterElifStatement(self, ctx:HelixParser.ElifStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#elifStatement.
    def exitElifStatement(self, ctx:HelixParser.ElifStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#elseStatement.
    def enterElseStatement(self, ctx:HelixParser.ElseStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#elseStatement.
    def exitElseStatement(self, ctx:HelixParser.ElseStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#innerBlockStatement.
    def enterInnerBlockStatement(self, ctx:HelixParser.InnerBlockStatementContext):
        pass

    # Exit a parse tree produced by HelixParser#innerBlockStatement.
    def exitInnerBlockStatement(self, ctx:HelixParser.InnerBlockStatementContext):
        pass


    # Enter a parse tree produced by HelixParser#binaryExpression.
    def enterBinaryExpression(self, ctx:HelixParser.BinaryExpressionContext):
        pass

    # Exit a parse tree produced by HelixParser#binaryExpression.
    def exitBinaryExpression(self, ctx:HelixParser.BinaryExpressionContext):
        pass


    # Enter a parse tree produced by HelixParser#expression.
    def enterExpression(self, ctx:HelixParser.ExpressionContext):
        pass

    # Exit a parse tree produced by HelixParser#expression.
    def exitExpression(self, ctx:HelixParser.ExpressionContext):
        pass


    # Enter a parse tree produced by HelixParser#term.
    def enterTerm(self, ctx:HelixParser.TermContext):
        pass

    # Exit a parse tree produced by HelixParser#term.
    def exitTerm(self, ctx:HelixParser.TermContext):
        pass


    # Enter a parse tree produced by HelixParser#factor.
    def enterFactor(self, ctx:HelixParser.FactorContext):
        pass

    # Exit a parse tree produced by HelixParser#factor.
    def exitFactor(self, ctx:HelixParser.FactorContext):
        pass



del HelixParser