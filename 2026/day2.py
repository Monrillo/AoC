# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 09:19:37 2026

@author: castelf
"""
from collections import Counter
import itertools as it

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2026\day2.txt','r') as f: program = f.read()

pattern = it.cycle('roygbv')
#program = 'vvvvvv'
distance = step = 0
waypoint = next(pattern)
cpt = 0
while cpt < len(program):
    p = program[cpt]
    waypoint = next(pattern)
    step += 1
    while p != waypoint:
        waypoint = next(pattern)
        step += 1
    distance += step
    step = 0
    cpt += 1

print("Part 1:", distance)

count = Counter(program)
print("Part 2:", sum([6*int(x) for x in count.values()]) - 5)
