#!/usr/bin/env python3
"""Exact universal rational seed reduction of original first-active tails."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,prod,factorial,gcd
import json
ROOT=Path(__file__).resolve().parent

def rising(x,k):return prod((x+i for i in range(k)),start=F(1))
def falling(x,k):return prod((x-i for i in range(k)),start=F(1))
def R(l,delta,x):
 z=x*0
 for j in range(4*l+delta+1):
  shift=falling(3*x-delta,l-j) if j<=l else 1/rising(3*x-delta+1,j-l)
  z+=factorial(delta)*rising(7*x-delta+1,3*l+j)*shift/(factorial(4*l+delta-j)*rising(4*x-delta+1,j))
 return z
# Dual rational arithmetic differentiates the same finite sum exactly.
class D:
 def __init__(self,v,d=0):self.v=F(v);self.d=F(d)
 def __add__(a,b):
  if not isinstance(b,D):b=D(b)
  return D(a.v+b.v,a.d+b.d)
 __radd__=__add__
 def __neg__(a):return D(-a.v,-a.d)
 def __sub__(a,b):return a+-b
 def __rsub__(a,b):return -a+b
 def __mul__(a,b):
  if not isinstance(b,D):b=D(b)
  return D(a.v*b.v,a.d*b.v+a.v*b.d)
 __rmul__=__mul__
 def __truediv__(a,b):
  if not isinstance(b,D):b=D(b)
  return D(a.v/b.v,(a.d*b.v-a.v*b.d)/(b.v*b.v))
 def __rtruediv__(a,b):return D(b)/a

def mod(v,n):return v.numerator*pow(v.denominator,-1,n)%n
def prime(p):return p>1 and all(p%d for d in range(2,int(p**.5)+1))
def tail(m,a):return sum(comb(3*m,k-m)*comb(3*m+k,3*m) for k in range(max(a,m),4*m+1))
def term(m,a):return comb(3*m,a-m)*comb(3*m+a,3*m)
