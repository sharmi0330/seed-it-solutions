"""
Problem: Q0.49 - Find Cartesian Quadrant of Point
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

x,y=map(int,input().split())
if (x==0 and y==0):
  print("Point lies at the origin")
elif(x>0 and y>0):
  print("Point lies in the First quandrant")
elif(x<0 and y>0):
  print("Point lies in the Second quandrant")
elif(x<0 and y<0):
  print("Point lies in the Third quandrant ")
elif(x>0 and y<0):
  print("Point lies in the Fourth quandrant")
