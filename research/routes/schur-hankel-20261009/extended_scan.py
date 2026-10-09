from explore import *
from pathlib import Path
OUT=Path(__file__).parent
allrows=json.load(open(OUT/'extended_scan.json')) if (OUT/'extended_scan.json').exists() else []
finished={(v['M'],tuple(v['q']),v['d'],v['B']) for v in allrows}
for M in [8,10,12,14,16,18,20,24,30,32]:
 r=int(s.totient(M))//2
 q=tuple((j+1)*(-1)**j for j in range(r))
 for d in ([3,6,10] if M<=18 else [3,6]):
  for B in [0,d//2,d]:
   if (M,q,d,B) in finished:continue
   t=time.time();v=evaluate(M,q,d,B)
   # Native determinant only has primes up to M*A in the denominator.
   # The remaining exact denominator norm is due to normalization.
   if not v['zero']:
    nd=int(v['den_norm']); big=nd
    for p in s.primerange(2,M*v['A']+1):
     while big%p==0:big//=p
    v['new_prime_den_norm']=str(big)
    v['log_new_prime_den_per_d2']=lograt(big)/d**2
   allrows.append(v)
   print(M,d,B,round(v.get('log_certificate_per_d2',0),6),round(v.get('log_new_prime_den_per_d2',0),6),round(time.time()-t,3),flush=True)
   json.dump(allrows,open(OUT/'extended_scan.json','w'),indent=2)
