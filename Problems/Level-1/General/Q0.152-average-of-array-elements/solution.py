"""
Problem: Q0.152 - Average of Array Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-23
Language: python
"""

n=int(input())
arr=list(map(int,input().split()))
total=sum(arr)
avg=abs(total)//n
if total<0:
  avg=-avg
print(avg)
