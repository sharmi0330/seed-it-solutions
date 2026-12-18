"""
Problem: Q0.29 - Sort Three Integers
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a,b,c=map(int,input().split())
if (a>b):
  a,b=b,a
if(a>c):
  a,c=c,a
if(b>c):
  b,c=c,b
print(a,b,c)
