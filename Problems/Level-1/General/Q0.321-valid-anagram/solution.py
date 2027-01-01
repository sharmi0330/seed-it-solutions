"""
Problem: Q0.321 - Valid Anagram
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

s=input()
t=input()
if sorted(s)==sorted(t):
  print("true")
else:
  print("false")
