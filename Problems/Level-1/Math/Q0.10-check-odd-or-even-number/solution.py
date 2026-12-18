"""
Problem: Q0.10 - Check Odd or Even Number
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-18
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    a=int(input())
    if(a%2==0):
        print("Even")
    else:
        print("Odd")
    pass

if __name__ == '__main__':
    main()
