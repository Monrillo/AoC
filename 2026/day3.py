# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 09:48:58 2026

@author: castelf
"""

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2026\day3.txt','r') as f: lines = f.read().splitlines()

# lines = [
# '.##..',
# '.##.#',
# '.....',
# '#.##.',
# '..##.'
# ]

# lines = [
# '#####',
# '#####',
# '#####',
# '#####',
# '#####'
# ]

# lines = [
# '#.###',
# '.##.#',
# '##.##',
# '.#.#.',
# '.##.#'
# ]

# lines = [
# '#######',
# '#######',
# '#######',
# '#######',
# '#######',
# '#######',
# '#######'  
# ]


field = [list(line) for line in lines]
size = len(lines)
trees = []
for l in range(size):
    for c in range(size):
        if field[l][c] == '#':
            trees.append((l,c))
        else:
            continue

square_number = shift_square_number = 0
while trees:
    l,c = trees.pop(0)
    possib_trees = []
    for angle in range(c+1):
        possib_trees += [tree for tree in trees if tree[0]==l + angle and tree[1]>c]
    for p in possib_trees:
        angle = p[0] - l
        length = p[1] - c
        if (l + length, c - angle) in trees and (l + length + angle, c + length - angle) in trees:
            if angle == 0 : square_number += 1
            shift_square_number += 1
                    
print('Part 1:', square_number)

print('Part 2:', shift_square_number)
