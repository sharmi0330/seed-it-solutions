# [Q1195] Fizz Buzz Multithreaded Problem

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-orange?style=flat-square) ![Category](https://img.shields.io/badge/Category-Math-blue?style=flat-square) ![Track](https://img.shields.io/badge/Track-LCD-6366f1?style=flat-square) ![Platform](https://img.shields.io/badge/Platform-SEED--IT-4f46e5?style=flat-square)

| Field | Value |
| :--- | :--- |
| **Question ID** | `Q1195` |
| **Level** | Topic Practice |
| **Category** | Math |
| **Difficulty** | Medium |
| **QB Track** | `LCD` |
| **Limits** | 2000 ms / 256 MB |

## Problem Statement

You have the four functions:

* `printFizz` that prints the word `"fizz"` to the console,
* `printBuzz` that prints the word `"buzz"` to the console,
* `printFizzBuzz` that prints the word `"fizzbuzz"` to the console, and
* `printNumber` that prints a given integer to the console.

You receive an instance of the class `FizzBuzz` that has four functions: `fizz`, `buzz`, `fizzbuzz` and `number`. The same instance of `FizzBuzz` will be passed to four different threads:

* **Thread A:** calls `fizz()` that should output the word `"fizz"`.
* **Thread B:** calls `buzz()` that should output the word `"buzz"`.
* **Thread C:** calls `fizzbuzz()` that should output the word `"fizzbuzz"`.
* **Thread D:** calls `number()` that should only output the integers.

Modify the given class to output the series `[1, 2, "fizz", 4, "buzz", ...]` where the `ith` token (**1-indexed**) of the series is:

* `"fizzbuzz"` if `i` is divisible by `3` and `5`,
* `"fizz"` if `i` is divisible by `3` and not `5`,
* `"buzz"` if `i` is divisible by `5` and not `3`, or
* `i` if `i` is not divisible by `3` or `5`.

Create an implementation of the `FizzBuzz` class:

* `FizzBuzz(int n)` Initializes the object with the number `n` that represents the length of the sequence that should be printed.
* `void fizz(printFizz)` Calls `printFizz` to output `"fizz"`.
* `void buzz(printBuzz)` Calls `printBuzz` to output `"buzz"`.
* `void fizzbuzz(printFizzBuzz)` Calls `printFizzBuzz` to output `"fizzbuzz"`.
* `void number(printNumber)` Calls `printnumber` to output the numbers.

**Example 1:**

```
Input: n = 15
Output: [1,2,"fizz",4,"buzz","fizz",7,8,"fizz","buzz",11,"fizz",13,14,"fizzbuzz"]
```

**Example 2:**

```
Input: n = 5
Output: [1,2,"fizz",4,"buzz"]
```

**Constraints:**

* `1 <= n <= 50`

## Input Format

Single line: JSON array of all arguments, e.g. [arg1, arg2, ...]

## Output Format

Single line: JSON-serialised return value

## Examples

### Example 1

**Input:**
```text
[15]
```

**Expected Output:**
```text
[1,2,"fizz",4,"buzz","fizz",7,8,"fizz","buzz",11,"fizz",13,14,"fizzbuzz"]
```

### Example 2

**Input:**
```text
[5]
```

**Expected Output:**
```text
[1,2,"fizz",4,"buzz"]
```

## Constraints

- `1 <= input.length <= 10^4`
- `1 <= elements <= 10^4`
- `Time complexity must be optimized to run within execution limits.`

## Tags

`concurrency` 

## Asked By Companies

`Google` `Meta` `Microsoft` `Nvidia` `Gartner`

---
*Solved on [SEED-IT Platform](https://seed-it.com).*
