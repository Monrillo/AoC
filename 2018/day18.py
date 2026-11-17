# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 15:58:43 2026

@author: castelf
"""

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2018\day18.txt','r') as f: carte=f.read().splitlines()

# carte=[
# '.#.#...|#.',
# '.....#|##|',
# '.|..|...#.',
# '..|#.....#',
# '#.#|||#|#|',
# '...#.||...',
# '.|....|...',
# '||...#|.#|',
# '|.||||..|.',
# '...#.|..|.'
# ]

def render(chart):
    print('\n'.join(chart))

size = len(carte)
neighbors = set(((-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)))

# print('Initial state:')
# render(carte)

resources = []

for minute in range(1000):
    new_carte = []
    
    for l in range(size):
        line = ''
        for c in range(size):
            adjacent = [carte[l+n[0]][c+n[1]] for n in neighbors if 0<=l+n[0]<size and 0<=c+n[1]<size]
            if carte[l][c] == '.' and adjacent.count('|') >= 3:
                line += '|'
            elif carte[l][c] == '|' and adjacent.count('#') >= 3:
                line += '#'
            elif carte[l][c] == '#' and not (adjacent.count('#') >= 1 and adjacent.count('|') >= 1):
                line += '.'
            else:
                line += carte[l][c]
        new_carte.append(line)
    
    carte = new_carte.copy()
    resources.append(sum(c.count('#') for c in carte) * sum(c.count('|') for c in carte))
    #print(minute, ':', resource)

# print(f'After {minute} minutes')
# render(carte)

print('Part 1:', resources[9])

#####################################################################

# To visualize the periodicity
# And to notice the minimum value where the periodicity appears

import matplotlib.pyplot as plt

plt.subplots(figsize=(10,10))
plt.plot(resources)
plt.show()

#####################################################################

import numpy as np

resources = np.array(resources)
periodicity = np.diff(np.where(resources == resources[-1]))[0][-1]

# Same value as for 1000000000
# We begin at 700 to be sure to be in the periodic zone
value = 700 + (1000000000 - 700) % periodicity -1

print('Part 2:', resources[value])
