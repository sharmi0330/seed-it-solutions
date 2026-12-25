"""
Problem: Q0.181 - Check Palindrome Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

n=input()
if n==n[::-1]:
  print("Yes")
else:
  print("No")
