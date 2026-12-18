"""
Problem: Q0.28 - Maximum of Three Numbers using Ternary
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a,b,c=map(int,input().split())
if (a>=b)and(a>=c):
  print(a)
elif(b>=a)and(b>=c):
  print(b)
else:
  print(c)
