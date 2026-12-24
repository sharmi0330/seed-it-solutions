"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-24
Language: python
"""

s=input()
d={}
for i in s:
  if i!= ' ':
      d[i]=d.get(i,0)+1
m=max(d,key=d.get)
print(m+":"+str(d[m]))
