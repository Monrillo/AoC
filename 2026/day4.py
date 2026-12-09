# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 10:22:46 2026

@author: castelf
"""
import itertools as it
from collections import Counter

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2026\day4.txt','r') as f: lines = f.read().splitlines()

lines = [
'rgbrgbrgbr',
'?rv',
'o??v???y',
'??bg?v??',
'??b?????',
'???'
]

##############################################################################

# This function fills in for `l*n`
count = lambda box: sum(1 for _ in box)
# This function fills in for `rang*`
span = lambda start, stop: (
    (n := start - 1,) and [n := n + 1 for _ in [0] * (stop - start)]
)

amount_is_valid = lambda colorstrip, n: all(
    count({*colorstrip[i::n]} - {"?"}) <= 1
    for i in span(0, n)
)
first_valid_amount = lambda colorstrip: [
    n for n in span(1, count(colorstrip) + 1)
    if amount_is_valid(colorstrip, n)
][0]

colorstrips = list(row.strip() for row in lines)
print("Part 1:", sum(map(first_valid_amount, colorstrips)))
print("Part 2:", first_valid_amount("".join(colorstrips)))


colorstrip = list(lines[0])

count(colorstrip)
span(1, count(colorstrip) + 1)
amount_is_valid(colorstrip, 1)

##############################################################################

instrs = []
final = ""
for instr in lines:
    instr = instr.strip()
    instrs += [instr]
    final += instr

instrs += [final]

counting = lambda max, jump, start: [out := [0], [out.__iadd__([v + jump]) for v in out if max - v > start], out][-1]
vals = lambda g: sum((1 for _ in g))

solutions =[]

for glyphs in instrs:
    window = 0
    max_window = vals(glyphs)
    winning_window = max_window
    for window in [w for w in counting(max_window,1,1) if w]:
        subgroups = [glyphs[i:i+window] for i in counting(vals(glyphs), window,0) if glyphs[i:i+window]]
        found = 1
        for i in counting(vals(subgroups) - 1, 1, 0):
            if found:
                for j in [j for j in counting(vals(subgroups) - 1, 1, 0) if j > i]:
                    if found:
                        for (l,r) in zip(subgroups[i], subgroups[j]):
                            if l != r and not (l == '?' or r == '?'):
                                found = 0
        if found:
            winning_window = min(winning_window, window)
    solutions += [winning_window]

sols = vals(solutions)
print(sum(solutions[:sols-1]), solutions[sols-1])

##############################################################################

def check(pattern, line):
    seq = it.cycle(pattern)
    sequence = [next(seq) for i in range (len(line))]
    return all(line[i] == '?' or line[i] == sequence[i] for i in range(len(line)))

instr = 0
for line in lines:
    count = Counter(line)
    letters = [k for k in count.keys() if k != '?']
    if len(letters) <= 1:
        instr += 1
    else:
        good = any(check(pattern, line) for pattern in it.product(letters, repeat=len(letters)))
        ad = 0
        while not good:
            ad += 1
            good = any(check(pattern, line) for pattern in it.product(letters, repeat=len(letters) + ad))
        instr += len(letters) + ad

print("Part 1:", instr)

 



cpt = 0

while cpt < len(l):
    if l[cpt] == '?' or l[cpt] == next(seq):
        cpt += 1
    else:
        possib_pos = [j-1 for j in range(1, cpt + 2) if (cpt + 1) % j == 0]
        for pos in possib_pos:
            if pos > len(pattern):
                print('coucou')
            elif pos == len(pattern):
                pattern.append(l[cpt])
                seq = it.cycle(pattern)
                cpt = 0
                break
            elif pattern[pos] == 'x':
                pattern[pos] = l[cpt]
                seq = it.cycle(pattern)
                cpt = 0
                break
            else:
                continue



pos = possib_pos[1]
    

2%1

[j-1 for j in range(1, cpt+2) if cpt+1 % j == 0]


i = 1

test = 'florent'
test.replace(old, new)

