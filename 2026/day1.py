# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 09:25:13 2026

@author: castelf
"""

from collections import Counter

with open('C:\\Users\castelf\Documents\GitHub\AoC\\2026\day1.txt','r') as f: lines = f.readlines()

nums = [int(x.strip('\n')) for x in lines]
count = Counter(nums)
sort_count = sorted(count.items(), key=lambda count: count[1], reverse=True)
most_ids = [item[0] for item in sort_count[:3]]
least_ids = [item[0] for item in sort_count[-3:]]

print("Part 1:", most_ids[0] * most_ids[1] * most_ids[2])

print("Part 2:", least_ids[0] * least_ids[1] * least_ids[2])
