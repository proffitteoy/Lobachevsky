import sympy as s,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
from math import comb
from fractions import Fraction
m,k=s.symbols('m k')
counts={'symbolic_certificates':0,'integer_tail_recurrences':0,'boundary_ratios':0,'source_limits':0}
for e in (0,1):
 d=json.load(open(ROOT/f'telescoper_e{e}.json'))
 P=list(map(s.sympify,d['P'])); Q=sum(s.sympify(v)*k**i for i,v in enumerate(d['Q']))
 D=s.prod(4*m-k+v for v in range(1,9))
 nums=[s.prod(3*m+k+v-e for v in range(1,3*i+1))*s.prod(k-m-v for v in range(i))*s.prod(4*m-k+v for v in range(4*i+1,9)) for i in range(3)]
 cert=(3*m+k+1-e)*(4*m-k+8)*Q.subs(k,k+1)-(k-m)*(k-e)*Q-s.Add(*[P[i]*nums[i] for i in range(3)])
 assert s.Poly(cert,m,k).is_zero;counts['symbolic_certificates']+=1
 R=(k-m)*(k-e)*Q/D
 def tail(mm,aa):return sum(comb(3*mm,j)*comb(4*mm+j-e,3*mm) for j in range(max(0,aa-mm),3*mm+1))
 def term(mm,aa):return comb(3*mm,aa-mm)*comb(3*mm+aa-e,3*mm) if mm<=aa<=4*mm else 0
 for mm in range(1,22):
  for aa in range(mm+1,4*mm+1):
   lhs=sum(P[i].subs(m,mm)*tail(mm+i,aa) for i in range(3))
   rhs=-R.subs({m:mm,k:aa})*term(mm,aa)
   assert lhs==rhs,(e,mm,aa,lhs,rhs);counts['integer_tail_recurrences']+=1
 for mm in range(1,21):
  for aa in range(mm+2,4*mm+1):
   num=aa-mm;den=1
   for v in range(1,4):num*=3*mm+aa+v-e
   for v in range(1,5):den*=4*mm-aa+v
   assert Fraction(term(mm+1,aa),term(mm,aa))==Fraction(num,den)
   counts['boundary_ratios']+=1
 for a in [s.Rational(-1,6),s.Rational(1,6),s.Rational(-1,2),s.Rational(1,3),s.Rational(-1,3)]:
  rr=s.factor(R.subs(k,a)/P[2]);ratio=s.factor(rr.subs(m,m+1)/rr*(a-m)*s.prod(3*m+a+v-e for v in range(1,4))/s.prod(4*m-a+v for v in range(1,5)))
  assert s.limit(ratio,m,s.oo)==-s.Rational(27,256);counts['source_limits']+=1
out={'status':'passed','scope':'symbolic certificate identities and finite recurrence replay, not the counting theorem proof','counts':counts}
print(json.dumps(out,indent=2));open(ROOT/'telescoper-checks.json','w').write(json.dumps(out,indent=2))
