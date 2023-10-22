import re

lines = (x.strip() for x in open('input.txt'))
rules = {x[0:x.index(':')]: x[x.index(':') + 2:] for x in lines if len(x) > 1 and ':' in x}
msgs = [x.strip() for x in open('input.txt') if len(x) > 1 and ':' not in x]


def propagate_rules(rule='0'):
    res = ''
    if 'a' in rules[rule]:
        return 'a'
    elif 'b' in rules[rule]:
        return 'b'
    else:
        subs = re.findall(r'(\d+|\|)', rules[rule])
        for sub in subs:
            if sub == '|':
                res += '|'
            else:
                res += '(' + propagate_rules(sub) + ')'
    if rule == '0':
        res = '^' + res + '$'
    return res


rules_re = re.compile(propagate_rules())
print(sum([1 for msg in msgs if rules_re.match(msg)]))

# Part 2

rs, ms = open('input.txt').read().split('\n\n')
rs += '\n8: 42 | 42 8\n11: 42 31 | 42 11 31'  # part 2
rs = dict([line.split(': ') for line in rs.split('\n')])


def f(r='0', n=0):
    if n > 20: return ''
    if rs[r][0] == '"': return rs[r][1]
    return '(' + '|'.join([''.join([f(t, n + 1)
                                    for t in s.split()]) for s in rs[r].split('|')]) + ')'


r = re.compile(f())
print(len([*filter(r.fullmatch, ms.split())]))
