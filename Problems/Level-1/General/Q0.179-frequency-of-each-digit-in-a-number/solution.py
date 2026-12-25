"""
Problem: Q0.179 - Frequency of Each Digit in a Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

n=(input())
for i in range(10):
  print(i,":",n.count(str(i)))
