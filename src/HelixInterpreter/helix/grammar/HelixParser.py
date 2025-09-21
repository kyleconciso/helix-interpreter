# Generated from ./helix/grammar/Helix.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,38,174,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,1,0,1,0,1,0,1,1,5,1,41,8,
        1,10,1,12,1,44,9,1,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,3,
        2,57,8,2,1,3,1,3,1,3,1,3,1,3,1,3,1,4,1,4,1,4,1,4,1,5,1,5,1,5,1,5,
        1,6,1,6,1,6,1,6,1,7,1,7,1,7,3,7,80,8,7,1,8,1,8,1,8,1,8,1,8,5,8,87,
        8,8,10,8,12,8,90,9,8,1,8,1,8,1,8,1,8,5,8,96,8,8,10,8,12,8,99,9,8,
        1,8,1,8,1,8,1,9,1,9,1,9,1,9,1,9,1,9,1,10,1,10,1,10,1,10,1,10,1,10,
        5,10,116,8,10,10,10,12,10,119,9,10,1,10,3,10,122,8,10,1,11,1,11,
        1,11,1,11,1,11,1,11,1,12,1,12,1,12,1,13,1,13,4,13,135,8,13,11,13,
        12,13,136,1,14,1,14,1,14,5,14,142,8,14,10,14,12,14,145,9,14,1,15,
        1,15,1,15,5,15,150,8,15,10,15,12,15,153,9,15,1,16,1,16,1,16,5,16,
        158,8,16,10,16,12,16,161,9,16,1,17,1,17,1,17,1,17,1,17,1,17,1,17,
        1,17,1,17,3,17,172,8,17,1,17,0,0,18,0,2,4,6,8,10,12,14,16,18,20,
        22,24,26,28,30,32,34,0,3,1,0,10,11,1,0,12,13,2,0,4,4,35,35,177,0,
        36,1,0,0,0,2,42,1,0,0,0,4,56,1,0,0,0,6,58,1,0,0,0,8,64,1,0,0,0,10,
        68,1,0,0,0,12,72,1,0,0,0,14,76,1,0,0,0,16,81,1,0,0,0,18,103,1,0,
        0,0,20,109,1,0,0,0,22,123,1,0,0,0,24,129,1,0,0,0,26,134,1,0,0,0,
        28,138,1,0,0,0,30,146,1,0,0,0,32,154,1,0,0,0,34,171,1,0,0,0,36,37,
        3,2,1,0,37,38,5,0,0,1,38,1,1,0,0,0,39,41,3,4,2,0,40,39,1,0,0,0,41,
        44,1,0,0,0,42,40,1,0,0,0,42,43,1,0,0,0,43,3,1,0,0,0,44,42,1,0,0,
        0,45,57,3,6,3,0,46,57,3,8,4,0,47,57,3,10,5,0,48,57,3,12,6,0,49,57,
        3,14,7,0,50,57,3,16,8,0,51,57,3,18,9,0,52,57,3,20,10,0,53,57,3,22,
        11,0,54,57,3,24,12,0,55,57,3,26,13,0,56,45,1,0,0,0,56,46,1,0,0,0,
        56,47,1,0,0,0,56,48,1,0,0,0,56,49,1,0,0,0,56,50,1,0,0,0,56,51,1,
        0,0,0,56,52,1,0,0,0,56,53,1,0,0,0,56,54,1,0,0,0,56,55,1,0,0,0,57,
        5,1,0,0,0,58,59,5,35,0,0,59,60,5,1,0,0,60,61,5,9,0,0,61,62,5,2,0,
        0,62,63,3,28,14,0,63,7,1,0,0,0,64,65,5,35,0,0,65,66,5,1,0,0,66,67,
        5,9,0,0,67,9,1,0,0,0,68,69,5,35,0,0,69,70,5,2,0,0,70,71,3,28,14,
        0,71,11,1,0,0,0,72,73,5,35,0,0,73,74,5,20,0,0,74,75,3,28,14,0,75,
        13,1,0,0,0,76,77,5,35,0,0,77,79,5,23,0,0,78,80,5,35,0,0,79,78,1,
        0,0,0,79,80,1,0,0,0,80,15,1,0,0,0,81,82,5,27,0,0,82,83,5,31,0,0,
        83,88,3,6,3,0,84,85,5,3,0,0,85,87,3,6,3,0,86,84,1,0,0,0,87,90,1,
        0,0,0,88,86,1,0,0,0,88,89,1,0,0,0,89,91,1,0,0,0,90,88,1,0,0,0,91,
        92,3,28,14,0,92,97,3,14,7,0,93,94,5,3,0,0,94,96,3,14,7,0,95,93,1,
        0,0,0,96,99,1,0,0,0,97,95,1,0,0,0,97,98,1,0,0,0,98,100,1,0,0,0,99,
        97,1,0,0,0,100,101,5,32,0,0,101,102,3,26,13,0,102,17,1,0,0,0,103,
        104,5,26,0,0,104,105,5,31,0,0,105,106,3,28,14,0,106,107,5,32,0,0,
        107,108,3,26,13,0,108,19,1,0,0,0,109,110,5,28,0,0,110,111,5,31,0,
        0,111,112,3,28,14,0,112,113,5,32,0,0,113,117,3,26,13,0,114,116,3,
        22,11,0,115,114,1,0,0,0,116,119,1,0,0,0,117,115,1,0,0,0,117,118,
        1,0,0,0,118,121,1,0,0,0,119,117,1,0,0,0,120,122,3,24,12,0,121,120,
        1,0,0,0,121,122,1,0,0,0,122,21,1,0,0,0,123,124,5,29,0,0,124,125,
        5,31,0,0,125,126,3,28,14,0,126,127,5,32,0,0,127,128,3,26,13,0,128,
        23,1,0,0,0,129,130,5,30,0,0,130,131,3,26,13,0,131,25,1,0,0,0,132,
        133,5,34,0,0,133,135,3,4,2,0,134,132,1,0,0,0,135,136,1,0,0,0,136,
        134,1,0,0,0,136,137,1,0,0,0,137,27,1,0,0,0,138,143,3,30,15,0,139,
        140,5,14,0,0,140,142,3,30,15,0,141,139,1,0,0,0,142,145,1,0,0,0,143,
        141,1,0,0,0,143,144,1,0,0,0,144,29,1,0,0,0,145,143,1,0,0,0,146,151,
        3,32,16,0,147,148,7,0,0,0,148,150,3,32,16,0,149,147,1,0,0,0,150,
        153,1,0,0,0,151,149,1,0,0,0,151,152,1,0,0,0,152,31,1,0,0,0,153,151,
        1,0,0,0,154,159,3,34,17,0,155,156,7,1,0,0,156,158,3,34,17,0,157,
        155,1,0,0,0,158,161,1,0,0,0,159,157,1,0,0,0,159,160,1,0,0,0,160,
        33,1,0,0,0,161,159,1,0,0,0,162,172,7,2,0,0,163,164,5,31,0,0,164,
        165,3,30,15,0,165,166,5,32,0,0,166,172,1,0,0,0,167,168,5,31,0,0,
        168,169,3,28,14,0,169,170,5,32,0,0,170,172,1,0,0,0,171,162,1,0,0,
        0,171,163,1,0,0,0,171,167,1,0,0,0,172,35,1,0,0,0,12,42,56,79,88,
        97,117,121,136,143,151,159,171
    ]

class HelixParser ( Parser ):

    grammarFileName = "Helix.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "':'", "':='", "','", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'+'", "'-'", "'*'", "'/'", "<INVALID>", "'>'", "'>='", 
                     "'<'", "'<='", "'=='", "<INVALID>", "'<<'", "'>>'", 
                     "<INVALID>", "'++'", "'--'", "'while'", "'for'", "'if'", 
                     "'elif'", "'else'", "'('", "')'", "'='", "'    '", 
                     "<INVALID>", "<INVALID>", "' '" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "LITERAL", "STRING", "DOUBLE", "INT", "BOOL", "TYPENAME", 
                      "PLUS", "MINUS", "TIMES", "DIVIDE", "COMPARISON", 
                      "GREATER", "GREATEREQUALS", "LESSER", "LESSEREQUALS", 
                      "EQUALS", "SHIFT", "LSHIFT", "RSHIFT", "UPDATER", 
                      "INCREMENT", "DECREMENT", "WHILE", "FOR", "IF", "ELIF", 
                      "ELSE", "LPAREN", "RPAREN", "EQUAL", "INDENT", "IDENTIFIER", 
                      "WS", "SPACE", "COMMENT" ]

    RULE_program = 0
    RULE_root = 1
    RULE_statement = 2
    RULE_letSetStatement = 3
    RULE_letStatement = 4
    RULE_setStatement = 5
    RULE_shiftStatement = 6
    RULE_updateStatement = 7
    RULE_forStatement = 8
    RULE_whileStatement = 9
    RULE_ifStatement = 10
    RULE_elifStatement = 11
    RULE_elseStatement = 12
    RULE_innerBlockStatement = 13
    RULE_binaryExpression = 14
    RULE_expression = 15
    RULE_term = 16
    RULE_factor = 17

    ruleNames =  [ "program", "root", "statement", "letSetStatement", "letStatement", 
                   "setStatement", "shiftStatement", "updateStatement", 
                   "forStatement", "whileStatement", "ifStatement", "elifStatement", 
                   "elseStatement", "innerBlockStatement", "binaryExpression", 
                   "expression", "term", "factor" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    LITERAL=4
    STRING=5
    DOUBLE=6
    INT=7
    BOOL=8
    TYPENAME=9
    PLUS=10
    MINUS=11
    TIMES=12
    DIVIDE=13
    COMPARISON=14
    GREATER=15
    GREATEREQUALS=16
    LESSER=17
    LESSEREQUALS=18
    EQUALS=19
    SHIFT=20
    LSHIFT=21
    RSHIFT=22
    UPDATER=23
    INCREMENT=24
    DECREMENT=25
    WHILE=26
    FOR=27
    IF=28
    ELIF=29
    ELSE=30
    LPAREN=31
    RPAREN=32
    EQUAL=33
    INDENT=34
    IDENTIFIER=35
    WS=36
    SPACE=37
    COMMENT=38

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def root(self):
            return self.getTypedRuleContext(HelixParser.RootContext,0)


        def EOF(self):
            return self.getToken(HelixParser.EOF, 0)

        def getRuleIndex(self):
            return HelixParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = HelixParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 36
            self.root()
            self.state = 37
            self.match(HelixParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RootContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.StatementContext)
            else:
                return self.getTypedRuleContext(HelixParser.StatementContext,i)


        def getRuleIndex(self):
            return HelixParser.RULE_root

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRoot" ):
                listener.enterRoot(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRoot" ):
                listener.exitRoot(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRoot" ):
                return visitor.visitRoot(self)
            else:
                return visitor.visitChildren(self)




    def root(self):

        localctx = HelixParser.RootContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_root)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 42
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 53619982336) != 0):
                self.state = 39
                self.statement()
                self.state = 44
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def letSetStatement(self):
            return self.getTypedRuleContext(HelixParser.LetSetStatementContext,0)


        def letStatement(self):
            return self.getTypedRuleContext(HelixParser.LetStatementContext,0)


        def setStatement(self):
            return self.getTypedRuleContext(HelixParser.SetStatementContext,0)


        def shiftStatement(self):
            return self.getTypedRuleContext(HelixParser.ShiftStatementContext,0)


        def updateStatement(self):
            return self.getTypedRuleContext(HelixParser.UpdateStatementContext,0)


        def forStatement(self):
            return self.getTypedRuleContext(HelixParser.ForStatementContext,0)


        def whileStatement(self):
            return self.getTypedRuleContext(HelixParser.WhileStatementContext,0)


        def ifStatement(self):
            return self.getTypedRuleContext(HelixParser.IfStatementContext,0)


        def elifStatement(self):
            return self.getTypedRuleContext(HelixParser.ElifStatementContext,0)


        def elseStatement(self):
            return self.getTypedRuleContext(HelixParser.ElseStatementContext,0)


        def innerBlockStatement(self):
            return self.getTypedRuleContext(HelixParser.InnerBlockStatementContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = HelixParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_statement)
        try:
            self.state = 56
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 45
                self.letSetStatement()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 46
                self.letStatement()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 47
                self.setStatement()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 48
                self.shiftStatement()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 49
                self.updateStatement()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 50
                self.forStatement()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 51
                self.whileStatement()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 52
                self.ifStatement()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 53
                self.elifStatement()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 54
                self.elseStatement()
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 55
                self.innerBlockStatement()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LetSetStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(HelixParser.IDENTIFIER, 0)

        def TYPENAME(self):
            return self.getToken(HelixParser.TYPENAME, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_letSetStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLetSetStatement" ):
                listener.enterLetSetStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLetSetStatement" ):
                listener.exitLetSetStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLetSetStatement" ):
                return visitor.visitLetSetStatement(self)
            else:
                return visitor.visitChildren(self)




    def letSetStatement(self):

        localctx = HelixParser.LetSetStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_letSetStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.match(HelixParser.IDENTIFIER)
            self.state = 59
            self.match(HelixParser.T__0)
            self.state = 60
            self.match(HelixParser.TYPENAME)
            self.state = 61
            self.match(HelixParser.T__1)

            self.state = 62
            self.binaryExpression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LetStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(HelixParser.IDENTIFIER, 0)

        def TYPENAME(self):
            return self.getToken(HelixParser.TYPENAME, 0)

        def getRuleIndex(self):
            return HelixParser.RULE_letStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLetStatement" ):
                listener.enterLetStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLetStatement" ):
                listener.exitLetStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLetStatement" ):
                return visitor.visitLetStatement(self)
            else:
                return visitor.visitChildren(self)




    def letStatement(self):

        localctx = HelixParser.LetStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_letStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 64
            self.match(HelixParser.IDENTIFIER)
            self.state = 65
            self.match(HelixParser.T__0)
            self.state = 66
            self.match(HelixParser.TYPENAME)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SetStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(HelixParser.IDENTIFIER, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_setStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSetStatement" ):
                listener.enterSetStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSetStatement" ):
                listener.exitSetStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSetStatement" ):
                return visitor.visitSetStatement(self)
            else:
                return visitor.visitChildren(self)




    def setStatement(self):

        localctx = HelixParser.SetStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_setStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68
            self.match(HelixParser.IDENTIFIER)
            self.state = 69
            self.match(HelixParser.T__1)

            self.state = 70
            self.binaryExpression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ShiftStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(HelixParser.IDENTIFIER, 0)

        def SHIFT(self):
            return self.getToken(HelixParser.SHIFT, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_shiftStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterShiftStatement" ):
                listener.enterShiftStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitShiftStatement" ):
                listener.exitShiftStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitShiftStatement" ):
                return visitor.visitShiftStatement(self)
            else:
                return visitor.visitChildren(self)




    def shiftStatement(self):

        localctx = HelixParser.ShiftStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_shiftStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 72
            self.match(HelixParser.IDENTIFIER)
            self.state = 73
            self.match(HelixParser.SHIFT)

            self.state = 74
            self.binaryExpression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UpdateStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def UPDATER(self):
            return self.getToken(HelixParser.UPDATER, 0)

        def IDENTIFIER(self, i:int=None):
            if i is None:
                return self.getTokens(HelixParser.IDENTIFIER)
            else:
                return self.getToken(HelixParser.IDENTIFIER, i)

        def getRuleIndex(self):
            return HelixParser.RULE_updateStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUpdateStatement" ):
                listener.enterUpdateStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUpdateStatement" ):
                listener.exitUpdateStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUpdateStatement" ):
                return visitor.visitUpdateStatement(self)
            else:
                return visitor.visitChildren(self)




    def updateStatement(self):

        localctx = HelixParser.UpdateStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_updateStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 76
            self.match(HelixParser.IDENTIFIER)
            self.state = 77
            self.match(HelixParser.UPDATER)
            self.state = 79
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 78
                self.match(HelixParser.IDENTIFIER)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FOR(self):
            return self.getToken(HelixParser.FOR, 0)

        def LPAREN(self):
            return self.getToken(HelixParser.LPAREN, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def RPAREN(self):
            return self.getToken(HelixParser.RPAREN, 0)

        def innerBlockStatement(self):
            return self.getTypedRuleContext(HelixParser.InnerBlockStatementContext,0)


        def letSetStatement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.LetSetStatementContext)
            else:
                return self.getTypedRuleContext(HelixParser.LetSetStatementContext,i)


        def updateStatement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.UpdateStatementContext)
            else:
                return self.getTypedRuleContext(HelixParser.UpdateStatementContext,i)


        def getRuleIndex(self):
            return HelixParser.RULE_forStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterForStatement" ):
                listener.enterForStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitForStatement" ):
                listener.exitForStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStatement" ):
                return visitor.visitForStatement(self)
            else:
                return visitor.visitChildren(self)




    def forStatement(self):

        localctx = HelixParser.ForStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_forStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 81
            self.match(HelixParser.FOR)
            self.state = 82
            self.match(HelixParser.LPAREN)

            self.state = 83
            self.letSetStatement()
            self.state = 88
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==3:
                self.state = 84
                self.match(HelixParser.T__2)
                self.state = 85
                self.letSetStatement()
                self.state = 90
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 91
            self.binaryExpression()

            self.state = 92
            self.updateStatement()
            self.state = 97
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==3:
                self.state = 93
                self.match(HelixParser.T__2)
                self.state = 94
                self.updateStatement()
                self.state = 99
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 100
            self.match(HelixParser.RPAREN)
            self.state = 101
            self.innerBlockStatement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhileStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHILE(self):
            return self.getToken(HelixParser.WHILE, 0)

        def LPAREN(self):
            return self.getToken(HelixParser.LPAREN, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def RPAREN(self):
            return self.getToken(HelixParser.RPAREN, 0)

        def innerBlockStatement(self):
            return self.getTypedRuleContext(HelixParser.InnerBlockStatementContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_whileStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhileStatement" ):
                listener.enterWhileStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhileStatement" ):
                listener.exitWhileStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhileStatement" ):
                return visitor.visitWhileStatement(self)
            else:
                return visitor.visitChildren(self)




    def whileStatement(self):

        localctx = HelixParser.WhileStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_whileStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 103
            self.match(HelixParser.WHILE)
            self.state = 104
            self.match(HelixParser.LPAREN)
            self.state = 105
            self.binaryExpression()
            self.state = 106
            self.match(HelixParser.RPAREN)
            self.state = 107
            self.innerBlockStatement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(HelixParser.IF, 0)

        def LPAREN(self):
            return self.getToken(HelixParser.LPAREN, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def RPAREN(self):
            return self.getToken(HelixParser.RPAREN, 0)

        def innerBlockStatement(self):
            return self.getTypedRuleContext(HelixParser.InnerBlockStatementContext,0)


        def elifStatement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.ElifStatementContext)
            else:
                return self.getTypedRuleContext(HelixParser.ElifStatementContext,i)


        def elseStatement(self):
            return self.getTypedRuleContext(HelixParser.ElseStatementContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_ifStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStatement" ):
                listener.enterIfStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStatement" ):
                listener.exitIfStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStatement" ):
                return visitor.visitIfStatement(self)
            else:
                return visitor.visitChildren(self)




    def ifStatement(self):

        localctx = HelixParser.IfStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_ifStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 109
            self.match(HelixParser.IF)
            self.state = 110
            self.match(HelixParser.LPAREN)
            self.state = 111
            self.binaryExpression()
            self.state = 112
            self.match(HelixParser.RPAREN)
            self.state = 113
            self.innerBlockStatement()
            self.state = 117
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,5,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 114
                    self.elifStatement() 
                self.state = 119
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,5,self._ctx)

            self.state = 121
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.state = 120
                self.elseStatement()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElifStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ELIF(self):
            return self.getToken(HelixParser.ELIF, 0)

        def LPAREN(self):
            return self.getToken(HelixParser.LPAREN, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def RPAREN(self):
            return self.getToken(HelixParser.RPAREN, 0)

        def innerBlockStatement(self):
            return self.getTypedRuleContext(HelixParser.InnerBlockStatementContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_elifStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterElifStatement" ):
                listener.enterElifStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitElifStatement" ):
                listener.exitElifStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElifStatement" ):
                return visitor.visitElifStatement(self)
            else:
                return visitor.visitChildren(self)




    def elifStatement(self):

        localctx = HelixParser.ElifStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_elifStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 123
            self.match(HelixParser.ELIF)
            self.state = 124
            self.match(HelixParser.LPAREN)
            self.state = 125
            self.binaryExpression()
            self.state = 126
            self.match(HelixParser.RPAREN)
            self.state = 127
            self.innerBlockStatement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElseStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ELSE(self):
            return self.getToken(HelixParser.ELSE, 0)

        def innerBlockStatement(self):
            return self.getTypedRuleContext(HelixParser.InnerBlockStatementContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_elseStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterElseStatement" ):
                listener.enterElseStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitElseStatement" ):
                listener.exitElseStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElseStatement" ):
                return visitor.visitElseStatement(self)
            else:
                return visitor.visitChildren(self)




    def elseStatement(self):

        localctx = HelixParser.ElseStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_elseStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 129
            self.match(HelixParser.ELSE)
            self.state = 130
            self.innerBlockStatement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InnerBlockStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INDENT(self, i:int=None):
            if i is None:
                return self.getTokens(HelixParser.INDENT)
            else:
                return self.getToken(HelixParser.INDENT, i)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.StatementContext)
            else:
                return self.getTypedRuleContext(HelixParser.StatementContext,i)


        def getRuleIndex(self):
            return HelixParser.RULE_innerBlockStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInnerBlockStatement" ):
                listener.enterInnerBlockStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInnerBlockStatement" ):
                listener.exitInnerBlockStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInnerBlockStatement" ):
                return visitor.visitInnerBlockStatement(self)
            else:
                return visitor.visitChildren(self)




    def innerBlockStatement(self):

        localctx = HelixParser.InnerBlockStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_innerBlockStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 134 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 132
                    self.match(HelixParser.INDENT)
                    self.state = 133
                    self.statement()

                else:
                    raise NoViableAltException(self)
                self.state = 136 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,7,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BinaryExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(HelixParser.ExpressionContext,i)


        def COMPARISON(self, i:int=None):
            if i is None:
                return self.getTokens(HelixParser.COMPARISON)
            else:
                return self.getToken(HelixParser.COMPARISON, i)

        def getRuleIndex(self):
            return HelixParser.RULE_binaryExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBinaryExpression" ):
                listener.enterBinaryExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBinaryExpression" ):
                listener.exitBinaryExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBinaryExpression" ):
                return visitor.visitBinaryExpression(self)
            else:
                return visitor.visitChildren(self)




    def binaryExpression(self):

        localctx = HelixParser.BinaryExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_binaryExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 138
            self.expression()
            self.state = 143
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==14:
                self.state = 139
                self.match(HelixParser.COMPARISON)
                self.state = 140
                self.expression()
                self.state = 145
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.TermContext)
            else:
                return self.getTypedRuleContext(HelixParser.TermContext,i)


        def PLUS(self, i:int=None):
            if i is None:
                return self.getTokens(HelixParser.PLUS)
            else:
                return self.getToken(HelixParser.PLUS, i)

        def MINUS(self, i:int=None):
            if i is None:
                return self.getTokens(HelixParser.MINUS)
            else:
                return self.getToken(HelixParser.MINUS, i)

        def getRuleIndex(self):
            return HelixParser.RULE_expression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpression" ):
                listener.enterExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpression" ):
                listener.exitExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)




    def expression(self):

        localctx = HelixParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_expression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 146
            self.term()
            self.state = 151
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==10 or _la==11:
                self.state = 147
                _la = self._input.LA(1)
                if not(_la==10 or _la==11):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 148
                self.term()
                self.state = 153
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TermContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def factor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(HelixParser.FactorContext)
            else:
                return self.getTypedRuleContext(HelixParser.FactorContext,i)


        def TIMES(self, i:int=None):
            if i is None:
                return self.getTokens(HelixParser.TIMES)
            else:
                return self.getToken(HelixParser.TIMES, i)

        def DIVIDE(self, i:int=None):
            if i is None:
                return self.getTokens(HelixParser.DIVIDE)
            else:
                return self.getToken(HelixParser.DIVIDE, i)

        def getRuleIndex(self):
            return HelixParser.RULE_term

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTerm" ):
                listener.enterTerm(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTerm" ):
                listener.exitTerm(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTerm" ):
                return visitor.visitTerm(self)
            else:
                return visitor.visitChildren(self)




    def term(self):

        localctx = HelixParser.TermContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_term)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 154
            self.factor()
            self.state = 159
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==12 or _la==13:
                self.state = 155
                _la = self._input.LA(1)
                if not(_la==12 or _la==13):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 156
                self.factor()
                self.state = 161
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FactorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(HelixParser.IDENTIFIER, 0)

        def LITERAL(self):
            return self.getToken(HelixParser.LITERAL, 0)

        def LPAREN(self):
            return self.getToken(HelixParser.LPAREN, 0)

        def expression(self):
            return self.getTypedRuleContext(HelixParser.ExpressionContext,0)


        def RPAREN(self):
            return self.getToken(HelixParser.RPAREN, 0)

        def binaryExpression(self):
            return self.getTypedRuleContext(HelixParser.BinaryExpressionContext,0)


        def getRuleIndex(self):
            return HelixParser.RULE_factor

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFactor" ):
                listener.enterFactor(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFactor" ):
                listener.exitFactor(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFactor" ):
                return visitor.visitFactor(self)
            else:
                return visitor.visitChildren(self)




    def factor(self):

        localctx = HelixParser.FactorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_factor)
        self._la = 0 # Token type
        try:
            self.state = 171
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 162
                _la = self._input.LA(1)
                if not(_la==4 or _la==35):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 163
                self.match(HelixParser.LPAREN)
                self.state = 164
                self.expression()
                self.state = 165
                self.match(HelixParser.RPAREN)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 167
                self.match(HelixParser.LPAREN)
                self.state = 168
                self.binaryExpression()
                self.state = 169
                self.match(HelixParser.RPAREN)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





