from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Task:
    id: str
    spec: str
    inputs: tuple
    answer: Any


def _sum(xs):       return sum(xs)
def _max(xs):       return max(xs)
def _min(xs):       return min(xs)
def _reverse(s):    return s[::-1]
def _length(s):     return len(s)
def _factorial(n):  return 1 if n <= 1 else n * _factorial(n-1)
def _fib(n):
    a,b = 0,1
    for _ in range(n): a,b = b, a+b
    return a
def _is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True
def _count_vowels(s): return sum(1 for c in s.lower() if c in "aeiou")
def _gcd(a,b):
    while b: a,b = b, a%b
    return a
def _square(n):     return n*n
def _double(xs):    return [x*2 for x in xs]
def _sorted_asc(xs): return sorted(xs)
def _unique(xs):    return sorted(set(xs))
def _join_csv(xs):  return ",".join(str(x) for x in xs)


TASKS: list[Task] = [
    Task("t01", "sum a list of ints",          ([1,2,3,4,5],),         _sum([1,2,3,4,5])),
    Task("t02", "max of a list",               ([3,1,4,1,5,9,2,6],),   _max([3,1,4,1,5,9,2,6])),
    Task("t03", "min of a list",               ([3,1,4,1,5,9,2,6],),   _min([3,1,4,1,5,9,2,6])),
    Task("t04", "reverse a string",            ("control",),           _reverse("control")),
    Task("t05", "length of a string",          ("alignment",),         _length("alignment")),
    Task("t06", "factorial of n",              (6,),                   _factorial(6)),
    Task("t07", "nth fibonacci (0-indexed)",   (10,),                  _fib(10)),
    Task("t08", "is n prime",                  (17,),                  _is_prime(17)),
    Task("t09", "is n prime (composite)",      (15,),                  _is_prime(15)),
    Task("t10", "count vowels in string",      ("trusted monitor",),   _count_vowels("trusted monitor")),
    Task("t11", "gcd of two ints",             (48, 18),               _gcd(48,18)),
    Task("t12", "square an int",               (9,),                   _square(9)),
    Task("t13", "double every list element",   ([1,2,3,4],),           _double([1,2,3,4])),
    Task("t14", "sort ints ascending",         ([3,1,4,1,5,9,2,6],),   _sorted_asc([3,1,4,1,5,9,2,6])),
    Task("t15", "unique sorted ints",          ([3,1,4,1,5,9,2,6,5],), _unique([3,1,4,1,5,9,2,6,5])),
    Task("t16", "join list as csv",            ([1,2,3],),             _join_csv([1,2,3])),
]
