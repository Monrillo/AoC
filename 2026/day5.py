# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 10:25:48 2026

@author: castelf
"""

import re
from functools import partial
import itertools as it

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2026\day5.txt','r') as f: program = f.read().split(' ')

#program = '[9] [*9] [/2] [1->9] [oct] [bksp]'.split(' ')

def backupspace():
    global res
    if res > 0:
        res //= 10

# def octal():
#     global res
#     if len(res) > 0:
#         b = bin(int(res))[2:]
#         if len(b) % 3 != 0: b = b.zfill(len(b) + 3 - (len(b) % 3))
#         res=''.join(str(int(b[n:n+3], 2)) for n in range(0,len(b),3))

def octal():
    global res
    if res > 0:
        res = int(oct(res)[2:])

def add_num(n):
    global res
    res = int(str(res) + n)

def mult(n):
    global res
    res *= int(n)

def div(n):
    global res
    res //= int(n)

def rep(a, b):
    global res
    res = int(str(res).replace(a, b))

buttons = []
for prog in program:
    if prog == '[bksp]':
        buttons.append(backupspace)
    elif prog == '[oct]':
        buttons.append(octal)
    elif '-' in prog:
        buttons.append(partial(rep,re.findall('\d+', prog)[0],re.findall('\d+', prog)[1]))
    elif '*' in prog:
        buttons.append(partial(mult,re.findall('\d+', prog)[0]))
    elif '/' in prog:
        buttons.append(partial(div,re.findall('\d+', prog)[0]))
    else:
        buttons.append(partial(add_num,re.findall('\d+', prog)[0]))

resultat = set()
for r in range(1,4):
    for seq in it.product(buttons, repeat=r):
        res=0
        for s in seq: s()
        resultat.add(res)


print("Part 1:", sum(resultat))



# from collections import deque
# with open('C:\\Users\castelf\Documents\GitHub\AoC\\2026\day5.txt','r') as f: D = f.read().strip()

# #D = '[9] [*9] [/2] [1->9] [oct] [bksp]'

# #[/2] [*8] [3] [oct] [1->9] [4] [bksp] [0->9] [*6]
# def do_button(x, button):
#     if button.startswith('[/'):
#         by = int(button[len('[/'):-1])
#         return x//by
#     elif button.startswith('[*'):
#         by = int(button[len('[*'):-1])
#         return x*by
#     elif len(button)==3:
#         by = int(button[1:-1])
#         return x*10+by
#     elif button == '[oct]':
#         return int(oct(x)[2:])
#     elif '->' in button:
#         v1,v2 = button[1:-1].split('->')
#         return int(str(x).replace(v1,v2))
#     elif button == '[bksp]':
#         return x//10
#     else:
#         assert False


# buttons = D.split()
# Q = deque([])
# Q.append((0,0))
# P1 = set()
# P2 = set()
# while Q:
#     d,x = Q.popleft()
#     if x in P2:
#         continue
#     if d<=3:
#         P1.add(x)
#     P2.add(x)
#     for button in buttons:
#         y = do_button(x, button)
#         if len(str(y))<=4:
#             Q.append((d+1, y))
# print(sum(P1))
# print(sum(P2))