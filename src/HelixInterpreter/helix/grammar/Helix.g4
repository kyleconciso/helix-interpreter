grammar Helix;

program: root EOF;

root: statement*;

statement
    : letSetStatement
    | letStatement
    | setStatement
    | shiftStatement
    | updateStatement
    | forStatement
    | whileStatement
    | ifStatement
    | elifStatement
    | elseStatement
    | innerBlockStatement
    ;

letSetStatement: IDENTIFIER ':' TYPENAME ':=' (binaryExpression);
letStatement: IDENTIFIER':'TYPENAME;
setStatement: IDENTIFIER':='(binaryExpression);
shiftStatement: IDENTIFIER SHIFT (binaryExpression);
updateStatement: (IDENTIFIER) UPDATER (IDENTIFIER)?;

forStatement: FOR LPAREN (letSetStatement(','letSetStatement)*) binaryExpression (updateStatement(','updateStatement)*) RPAREN innerBlockStatement;
whileStatement: WHILE LPAREN binaryExpression RPAREN innerBlockStatement;
ifStatement: IF LPAREN binaryExpression RPAREN innerBlockStatement elifStatement* elseStatement?;
elifStatement: ELIF LPAREN binaryExpression RPAREN innerBlockStatement;
elseStatement: ELSE innerBlockStatement;
innerBlockStatement: (INDENT statement)+;

binaryExpression: expression (COMPARISON expression)* ;
expression: term ((PLUS | MINUS) term)*;
term:  factor ((TIMES | DIVIDE) factor)*;
factor: (IDENTIFIER | LITERAL) | (LPAREN expression RPAREN) | (LPAREN binaryExpression RPAREN);


LITERAL: STRING | DOUBLE | INT | BOOL;
STRING: '"' (~["\r\n])* '"';
DOUBLE: [0-9]+[.][0-9]+;
INT: [0-9]+ ;
BOOL: 'true' | 'false';
TYPENAME: 'string' | 'double' | 'integer' | 'boolean';
PLUS: '+';
MINUS: '-';
TIMES: '*';
DIVIDE: '/';
COMPARISON: GREATER|GREATEREQUALS|LESSER|LESSEREQUALS|EQUALS;
GREATER: '>';
GREATEREQUALS: '>=';
LESSER: '<';
LESSEREQUALS: '<=';
EQUALS: '==';
SHIFT: LSHIFT | RSHIFT;
LSHIFT: '<<';
RSHIFT: '>>';
UPDATER: INCREMENT|DECREMENT;
INCREMENT: '++';
DECREMENT: '--';
WHILE: 'while';
FOR: 'for';
IF: 'if';
ELIF: 'elif';
ELSE: 'else';
LPAREN: '(';
RPAREN: ')';
EQUAL: '=';

INDENT: '    ';
IDENTIFIER: [a-zA-Z_][a-zA-Z0-9_]*;
WS: ([\t\r\n;]+) -> skip;
SPACE: ' ' -> skip;
COMMENT: '#'.*?('\n'|EOF) ->skip;