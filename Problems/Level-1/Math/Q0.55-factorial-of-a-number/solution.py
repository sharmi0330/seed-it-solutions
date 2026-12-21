"""
Problem: Q0.55 - Factorial of a Number
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-21
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

n=int(input())
f=1
for a in range(1,n+1):
    f=f*a
print(f)
