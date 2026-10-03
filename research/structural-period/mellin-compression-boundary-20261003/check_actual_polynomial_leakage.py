#!/usr/bin/env python3
"""Exact original-W leakage analogue, using W and W^2 moments only.
This does not evaluate the compressed sqrt(W) multiplier or its transcendental entries.
"""
from pathlib import Path
import sys,json
import sympy as sp
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'published/experiments/results/2026-09-30-arithmetic-integration'))
from algorithms import Field,bezout_regularizer,coefficients

def moment(C,cs,i,j,M):return sum((w/C.rat((a+1+M*i)*(a+1+M*j))for a,w in enumerate(cs)if w!=C.z),C.z)
def ldlt(C,A):
 n=len(A);L=[[C.z]*n for _ in range(n)];p=[]
 for j in range(n):
  d=A[j][j]-sum((L[j][k]*L[j][k]*p[k]for k in range(j)),C.z);p.append(d);assert d!=C.z;L[j][j]=C.o
  for i in range(j+1,n):L[i][j]=(A[i][j]-sum((L[i][k]*L[j][k]*p[k]for k in range(j)),C.z))/d
 return p

def main():
 rows=[]
 for M,q,n in [(8,[1,-2],2),(8,[1,-1],2),(12,[1,-2],2)]:
  C=Field(M);r=bezout_regularizer(C,q);t=r['t'];W=((1-t**M)**2*r['R']**2*r['S']).exquo(r['D']);cs,cs2=coefficients(C,W),coefficients(C,W*W)
  residues=[c for c in range(M)if any(cs[a]!=C.z for a in range(c,len(cs),M))];assert any(c!=0 for c in residues)and len(residues)>1
  inds=[(i,j)for i in range(n)for j in range(n)];N=n*n
  H=sp.Matrix([[sp.Rational(1,(1+M*(i+k))*(1+M*(j+l)))for k,l in inds]for i,j in inds]);hi=[[C.rat(v)for v in row]for row in H.inv().tolist()]
  A=[[moment(C,cs,i+k,j+l,M)for k,l in inds]for i,j in inds];B=[[moment(C,cs2,i+k,j+l,M)for k,l in inds]for i,j in inds]
  sq=C.mm(C.mm(A,hi),A);E=[[B[i][j]-sq[i][j]for j in range(N)]for i in range(N)];pivots=ldlt(C,E)
  summ=-int(C.psi.nth(1))
  def conjugate(z):
   a,b=C.cs(z);return C.rat(a+b*summ)-C.rat(b)*C.t
  assert all(C.sign(v)>0 and C.sign(conjugate(v))>0 for v in pivots)
  c=next(c for c in residues if c);J=max(j for j in range((len(cs)-1-c)//M+1)if cs[c+M*j]!=C.z);lead=cs[c+M*J]
  T=[]
  for i,j in inds:
   row=[]
   for k,l in inds:
    v=i+J-k
    row.append(cs[c+M*v]if v==j+J-l and 0<=v and c+M*v<len(cs)else C.z)
   T.append(row)
  assert C.det(T)==lead**N
  rows.append({'M':M,'q':q,'n':n,'dimension':N,'nonzero_residues':residues,'selected_noninteger_residue':c,'polynomial_leakage_defect_determinant_coordinates':[str(v)for v in C.cs(C.det(E))],'positive_LDL_pivots_both_embeddings':True,'selected_coefficient_minor_equals_leading_power':True})
 out={'status':'PASS','scope':'Three original positive weights, four-dimensional polynomial-W leakage; both embeddings via exact LDL, selected non-M residue coefficient minor. These checks do not numerically evaluate sqrt(W) moments and do not imply arithmetic bounds','rows':rows}
 (ROOT/'actual-polynomial-leakage-results.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 3 original weights; full rank4 in both embeddings; no sqrt-moment evaluation')
if __name__=='__main__':main()
