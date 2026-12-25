"""
Problem: Q0.183 - Swap Halves of Phone Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

n=input()
if len(n)==12:
  n=n[2:]
mid=len(n)//2
result=n[mid:]+n[:mid]
print(result)
