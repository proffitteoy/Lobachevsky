#!/usr/bin/env python3
"""Test the new cancellation bound along fixed s=4, without a limit claim."""
from pathlib import Path
import sys,json,time,argparse
import sympy as sp
from fractions import Fraction as F
from cancellation_refinement import RealCyclotomic,combine,score,choose_lattice
from global_cyclotomic import construct,serialize_model,denominator_ledger
from arithmetic_audit import audit_one
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--N',type=int,nargs='+',default=[5,8,12,15,16]);ap.add_argument('--m',type=int,nargs='+',default=[3,4,6]);args=ap.parse_args()
    dest=HERE/'extension_inputs';dest.mkdir(exist_ok=True)
    reportpath=HERE/'EXTENDED_CERTIFICATES.json';reports=json.loads(reportpath.read_text()) if reportpath.exists() else []
    olds=json.loads((HERE/'CANCELLATION_CERTIFICATES.json').read_text())
    for N in args.N:
        f=RealCyclotomic(N);r=f.r
        for m in args.m:
            n=2*m+4
            if any(x['N']==N and x['n']==n for x in reports):continue
            t=time.time();model=construct(f,n,m)
            data={'N':N,'r':r,'model':serialize_model(f,model),'denominators':denominator_ledger(f,model),'certificate':{'rows':sp.eye(r).tolist()}}
            p=dest/f'N{N}_n{n}_m{m}.json';p.write_text(json.dumps(data,indent=2,default=str),encoding='utf-8')
            # Integer convert the simple source seed.
            data['certificate']['rows']=[[int(x) for x in row] for row in sp.eye(r).tolist()]
            p.write_text(json.dumps(data,indent=2),encoding='utf-8')
            aud=audit_one(p);new=combine(f,data)
            best,ut=choose_lattice(new,sp.eye(r).tolist());kind='unimodular'
            content=int(aud['integral_lift_target_invariant_factors'][0]);prim=[[int(x)//content for x in row] for row in aud['integral_lift_target_basis_Q']]
            lift,lt=choose_lattice(new,prim)
            seeds=[x['best_combined']['rows'] for x in olds if x['N']==N]
            seeds+=[x['best_combined']['rows'] for x in reports if x['N']==N]
            for seed in seeds:
                c=score(seed,new)
                if F(c['score'])<F(best['score']):best=c;kind='earlier_integer_basis'
            if F(lift['score'])<F(best['score']):best=lift;kind='primitive_integral_lift_lattice'
            item={'N':N,'n':n,'m':m,'r':r,'s':4,'source_file':str(p.name),'arithmetic':aud,
              'phi_lower':str(new['phi_lower']),'sin_upper':str(new['sin_upper']),
              'combined_W_power_basis':[[f.serial(x) for x in col] for col in new['W']],
              'best_combined':best,'best_kind':kind,'integral_lift_certificate':lift,
              'unimodular_trials':ut,'integral_lift_trials':lt,'seconds':time.time()-t,
              'status':'exact finite lift and rational bounds, not infinite convergence'}
            reports.append(item);reportpath.write_text(json.dumps(reports,indent=2),encoding='utf-8')
            print(N,n,m,'score',best['score_diagnostic'],'height',best['height'],'lift',lift['score_diagnostic'],'Ddigits',aud['denominator_digits'],'sec',round(time.time()-t,2),flush=True)
if __name__=='__main__':main()
