import fileinput

import ply.lex as lex
from ply import yacc

tokens = ("NUMBER", "LPAREN", "RPAREN", "PLUS", "TIMES")


def t_NUMBER(t):
    r'\d+'
    try:
        t.value = int(t.value)
    except ValueError:
        print("Integer value too large %d", t.value)
        t.value = 0
    return t


t_ignore = '[ \t\r\n]'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_TIMES = r'\*'
t_PLUS = r'\+'


def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)


lexer = lex.lex(errorlog=lex.NullLogger())

# # Tokenize
# lexer.input(TEST)
# while True:
#     tok = lexer.token()
#     if not tok:
#         break  # No more input
#     print(tok)

PART = 2
# PART 1 - Precedence
if PART == 1:
    precedence = (
        ('left', 'PLUS', 'TIMES'),  # EQUAL... Go Left to Right
    )
else:
    precedence = (
        ('left', 'TIMES'),  # Lower precedence first...
        ('left', 'PLUS'),
    )


def p_expr_expr(p):
    'expr : LPAREN expr RPAREN'
    p[0] = p[2]


def p_expr_plus(p):
    'expr : expr PLUS expr'
    print(f"p = {p[1]} + {p[3]}")
    p[0] = p[1] + p[3]


def p_expr_times(p):
    'expr : expr TIMES expr'
    print(f"p = {p[1]} * {p[3]}")
    p[0] = p[1] * p[3]


def p_expr_number(p):
    'expr : NUMBER'
    p[0] = p[1]


def p_error(p):
    print(f"Syntax error in input! {p}")


parser = yacc.yacc(debug=True, write_tables=False)

fname = "input.txt"
# fname = "example1.txt"
# fname = "example2.txt"

sum = 0

lines = [*fileinput.input(files=fname)]
for line in lines:
    line = line.strip()
    result = parser.parse(line)
    print(result)
    sum = sum + result

print(f"Total: {sum}")
