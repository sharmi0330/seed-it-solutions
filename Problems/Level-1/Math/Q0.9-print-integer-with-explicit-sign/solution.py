"""
Problem: Q0.9 - Print Integer with Explicit Sign
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    n=int(input())
    if n >=0:
      print(f"{n:+d}")
    elif n < 0:
      print(n)
    else:
      print()
      pass

if __name__ == '__main__':
    main()
