# -*- coding: utf-8 -*-
"""
Created on Fri Nov 13 09:36:02 2026

@author: castelf
"""

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2018\day19.txt','r') as f: lines = f.read().splitlines()

# lines =[
# '#ip 0',
# 'seti 5 0 1',
# 'seti 6 0 2',
# 'addi 0 1 0',
# 'addr 1 2 3',
# 'setr 1 0 0',
# 'seti 8 0 4',
# 'seti 9 0 5'
# ]

def addr(reg,a,b,c):reg[c]=reg[a]+reg[b]
def addi(reg,a,b,c):reg[c]=reg[a]+b
def mulr(reg,a,b,c):reg[c]=reg[a]*reg[b]
def muli(reg,a,b,c):reg[c]=reg[a]*b
def banr(reg,a,b,c):reg[c]=reg[a]&reg[b]
def bani(reg,a,b,c):reg[c]=reg[a]&b
def borr(reg,a,b,c):reg[c]=reg[a]|reg[b]
def bori(reg,a,b,c):reg[c]=reg[a]|b
def setr(reg,a,b,c):reg[c]=reg[a]
def seti(reg,a,b,c):reg[c]=a
def gtir(reg,a,b,c):
    if a>reg[b]:reg[c]=1
    else: reg[c]=0
def gtri(reg,a,b,c):
    if reg[a]>b:reg[c]=1
    else: reg[c]=0
def gtrr(reg,a,b,c):
    if reg[a]>reg[b]:reg[c]=1
    else: reg[c]=0
def eqir(reg,a,b,c):
    if a==reg[b]:reg[c]=1
    else: reg[c]=0
def eqri(reg,a,b,c):
    if reg[a]==b:reg[c]=1
    else: reg[c]=0
def eqrr(reg,a,b,c):
    if reg[a]==reg[b]:reg[c]=1
    else: reg[c]=0


reg= [0, 0, 0, 0, 0, 0]
pointer = int(lines.pop(0).split(' ')[1])
cpt = 0

# We apply 30 instruction lines of the procedure to pick up the value of the register 2
while cpt < 30:
    com, a, b, c = lines[reg[pointer]].strip().split(' ')
    #line = 'ip='+ str(reg[pointer])
    #line += ' ' + str(reg) + ' '
    #line += com +'(reg,' + a +','+ b +','+ c +')'
    eval(com +'(reg,' + a +','+ b +','+ c +')')
    #line += ' ' + str(reg)
    reg[pointer] += 1
    #print(line)
    #output.append(line)
    cpt += 1

# with open("C:\\Users\castelf\Documents\GitHub\AoC\\2018\logfile.txt", "wt") as f:
#   f.write('\n'.join(output))

num = reg[2]

print('Part 1:', sum(i+1 for i in range(num) if num % (i+1) == 0))

reg= [1, 0, 0, 0, 0, 0]
cpt = 0

while cpt < 30:
    com, a, b, c = lines[reg[pointer]].strip().split(' ')
    eval(com +'(reg,' + a +','+ b +','+ c +')')
    reg[pointer] += 1
    cpt += 1


num = reg[2]

print('Part 2:', sum(i+1 for i in range(num) if num % (i+1) == 0))

