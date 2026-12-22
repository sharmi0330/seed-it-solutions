"""
Problem: Q0.76 - Consecutive Number Triangle Pattern
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-22
Language: python
"""

n=int(input())
for i in range(1,n+1):
  for j in range(1,i+1):
    print(j,end="")
  print()
