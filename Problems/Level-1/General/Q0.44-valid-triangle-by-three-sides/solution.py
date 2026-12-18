"""
Problem: Q0.44 - Valid Triangle by Three Sides
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a,b,c=map(int,input().split())
if(a+b>c and a+c>b and b+c>a):
  print("Valid")
else:
  print("Not Valid")
