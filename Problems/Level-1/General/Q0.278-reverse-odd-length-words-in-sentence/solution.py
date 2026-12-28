"""
Problem: Q0.278 - Reverse Odd Length Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

s=input()
words=s.split()
for i in range(len(words)):
  if len(words[i])%2!=0:
    words[i]=words[i][::-1]
print(" ".join(words))
