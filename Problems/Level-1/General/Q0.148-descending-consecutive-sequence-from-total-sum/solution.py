"""
Problem: Q0.148 - Descending Consecutive Sequence from Total Sum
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
for i in range(n):
  print(total-arr[i],end=" ")
