import fileinput

import ply.lex as lex
from ply import yacc

tokens = ("NUMBER", "RANGE_SEP", "CANDIDATE", "COLON", "TEXT")

states = (
    ('rhs', 'exclusive'),
)


def t_NUMBER(t):
    r'\d+'
    try:
        t.value = int(t.value)
    except ValueError:
        print("Integer value too large %d", t.value)
        t.value = 0
    return t


t_RANGE_SEP = r'\-'
t_CANDIDATE = r'\w'


def t_COLON(t):
    r'\:'
    t.lexer.begin('rhs')
    return t


def t_rhs_TEXT(t):
    r'\w+'
    t.lexer.begin('INITIAL')
    return t


t_ignore = '[ \t\r\n]'
t_rhs_ignore = '[ \t\r\n]'


def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)


def t_rhs_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)

# # Give the lexer some input
# for i in range(0, 2):
#     lexer.input(TEST)
#
#     # Tokenize
#     while True:
#         tok = lexer.token()
#         if not tok:
#             break  # No more input
#         print(tok)


def p_condition(p):
    """condition : crange COLON password"""
    #print("condition")
    p[0] = (p[1], p[3])


def p_crange(p):
    """crange : range CANDIDATE"""
    #print("crange")
    p[0] = (p[1], p[2])


def p_range(p):
    """range : NUMBER RANGE_SEP NUMBER"""
    start = p[1]
    stop = p[3]
    #print(f"Range: {start}-{stop}")
    p[0] = (start, stop)


def p_password(p):
    """password : TEXT"""
    #print(f"Password {p[1]}")
    p[0] = p[1]


def p_error(p):
    print(f"Syntax error in input! {p}")



lexer = lex.lex(errorlog=lex.NullLogger())
parser = yacc.yacc(debug=False, write_tables=False, errorlog=yacc.NullLogger())

num_valid = 0

lines = list(fileinput.input(files="input.txt"))
#lines = list(fileinput.input(files="example1.txt"))
for line in lines:
    crange, password = parser.parse(line.strip())
    start, stop = crange[0]
    candidate=crange[1]
    print(f"{start} {stop} {candidate} {password} ", end="")

    just_candidates = ''.join(filter(lambda c: c in [candidate], password))
    print(f"{len(just_candidates)} ", end="")
    if (len(just_candidates) >= start) and (len(just_candidates) <= stop):
        print ("OK")
        num_valid = num_valid + 1
    else:
        print("BAD")

print(num_valid)

num_valid_2 = 0

for line in lines:
    crange, password = parser.parse(line)
    start, stop = crange[0]
    candidate=crange[1]
    print(f"{start} {stop} {candidate} {password} ", end="")

    at_first = (password[start - 1] == candidate)
    at_second = (password[stop - 1] == candidate)
    if at_first ^ at_second:
        print ("OK")
        num_valid_2 = num_valid_2 + 1
    else:
        print("BAD")

print(num_valid_2)
