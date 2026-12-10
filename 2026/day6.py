# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:43:25 2026

@author: castelf
"""
import numpy as np

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2026\day6.txt','r') as f: lines = f.read().splitlines()

# lines =[
# '7-8',
# '6-9,8',
# '1-4,6',
# '5-7,6,2',
# '9-2,4',
# '3-1',
# '8-3'
# ]

links = {}
for line in lines:
    if int(line.split('-')[0]) in links:
        for x in line.split('-')[1].split(','):
            links[int(line.split('-')[0])].add(int(x))
    else:
        links[int(line.split('-')[0])] = set(int(x) for x in line.split('-')[1].split(','))

    for x in line.split('-')[1].split(','):
        if int(x) in links:
            links[int(x)].add(int(line.split('-')[0]))
        else:
            links[int(x)] = set()
            links[int(x)].add(int(line.split('-')[0]))


# Taille de la carte et directions
size = int(np.sqrt(len(links)))
#directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

border = [k for k in links if len(links[k]) == 3]
corner = [k for k in links if len(links[k]) == 2]

matrix = np.zeros((size, size), dtype=int)
x = 0
y = 0

# First and second line
c = corner.pop(0)
matrix[x, y] = c
matrix[x, y+1] = links[c].pop();links[matrix[x, y+1]].remove(c)
matrix[x+1, y] = links[c].pop();links[matrix[x+1, y]].remove(c)

for y in range(1, size - 1):
    if y == size - 2:
        el = [e for e in links[matrix[x, y]] if e in corner][0]
    else:
        el = [e for e in links[matrix[x, y]] if e in border][0]
    matrix[x, y+1] = el
    links[matrix[x, y]].remove(el)
    links[el].remove(matrix[x, y])
    matrix[x+1, y] = links[matrix[x, y]].pop()
    links[matrix[x+1, y-1]].remove(matrix[x+1, y])
    links[matrix[x+1, y]].remove(matrix[x+1, y-1])
    links[matrix[x+1, y]].remove(matrix[x, y])

c = matrix[x, size - 1]
matrix[x+1, size-1] = links[c].pop()
links[matrix[x+1, size-1]].remove(matrix[x, size-1])
links[matrix[x+1, size-1]].remove(matrix[x+1, size-2])
links[matrix[x+1, size-2]].remove(matrix[x+1, size-1])

# Other lines
for x in range(1, size - 1):
    for y in range(size):
        c = matrix[x, y]
        matrix[x+1, y] = links[c].pop()
        links[matrix[x+1, y]].remove(c)
        if y > 0:
            links[matrix[x+1, y]].remove(matrix[x+1, y-1])
            links[matrix[x+1, y-1]].remove(matrix[x+1, y])

print("Part 1:", matrix[size//2,size//2])

for i in range(4):
    m = np.rot90(matrix, k=i)
    x_1, y_1 = np.where(m == 1)[0][0], np.where(m == 1)[1][0]
    x_2, y_2 = np.where(m == 2)[0][0], np.where(m == 2)[1][0]
    x_3, y_3 = np.where(m == 3)[0][0], np.where(m == 3)[1][0]
    delta_x = x_2 - x_1
    delta_y = y_2 - y_1
    delta_x_2 = x_3 - x_2
    delta_y_2 = y_3 - y_2
    if delta_x == -18 and delta_y == 29 and delta_x_2 == 27 and delta_y_2 == -24:
        break

translate_x = 47 - x_1
translate_y = 30 - y_1

print("Part 2:", np.where(m == 2026)[0][0] + translate_x,',',  np.where(m == 2026)[1][0] + translate_y)

