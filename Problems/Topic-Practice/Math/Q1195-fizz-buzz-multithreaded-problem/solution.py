"""
Problem: Q1195 - Fizz Buzz Multithreaded Problem
Category: Math
Difficulty: Medium
Level: Topic Practice
Track: LCD
Tags: concurrency
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-21
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

import sys, json, math, collections, itertools, heapq, bisect, functools, random
from collections import deque, defaultdict, Counter
from heapq import heappush, heappop, heapify
from bisect import bisect_left, bisect_right, insort
from math import inf, gcd, lcm, comb, perm, sqrt, ceil, floor, log2
from functools import reduce, lru_cache, cache
from typing import *

# ----------------------------------------------------------------------
# YOUR SOLUTION  <- Write your code inside the method below
# ----------------------------------------------------------------------
class Solution:
    def fizzBuzz(self, n):
        a=[]
        for i in range(1,n+1):
            if(i%3==0 and i%5==0):
                a.append("fizzbuzz")
            elif(i%3==0):
                a.append("fizz")
            elif(i%5==0):
                a.append("buzz")
            else:
                a.append(i)
        return a        
        pass

# ----------------------------------------------------------------------
# DRIVER  (do not modify)
# ----------------------------------------------------------------------
if __name__ == '__main__':
    _raw = sys.stdin.read().strip()
    if _raw:
        _p = json.loads(_raw)
        _sol = Solution()
        _args = _p if (isinstance(_p, list) and len(_p) == 1) else [_p]
        _cargs = [_args[0]]
        _res = _sol.fizzBuzz(*_cargs)
        _out = _res
        print(json.dumps(_out, separators=(',', ':')))
