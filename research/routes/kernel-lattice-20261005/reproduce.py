#!/usr/bin/env python3
"""Verify frozen certificates in recomputed/, or rebuild bases with --rebuild."""
from __future__ import annotations
import argparse,hashlib,json,shutil,subprocess,sys
from pathlib import Path
sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent
SCRIPTS=('kernel_lattice.py','verify_ok.py','verify_reduction.py','transfer_check.py')

def run(args,cwd):
 subprocess.run([str(a)for a in args],cwd=cwd,check=True)

def prepare_hnf(work,name):
 t=(work/'input'/f'{name}.shell-solution').read_text().split();k,s=map(int,t[:2]);it=iter(map(int,t[3:]));Z=[[(next(it),next(it))for _ in range(s)]for _ in range(k)]
 T=[[v for a,b in row for v in(a,3*b)]for row in Z]+[[v for a,b in row for v in(b,a)]for row in Z]
 with(work/f'{name}.hnf-input').open('w')as f:
  f.write(f'{2*s} {2*k}\n')
  for j in range(2*s):f.write(' '.join(str(T[i][j])for i in range(2*k))+'\n')

def prepare_module(work,name):
 a=json.loads((work/f'{name}.kernel.json').read_text());k=a['k'];s=a['field_rank'];N=a['saturated_Z_basis']
 with(work/f'{name}.module-input').open('w')as f:
  f.write(f'{k} {s} {2*s}\n')
  for i in range(k):f.write(' '.join(z for j in range(2*s)for z in[N[i][j],N[k+i][j]])+'\n')

def exact_payload(x):
 if isinstance(x,dict):return {k:exact_payload(v)for k,v in x.items()if 'log' not in k.lower()}
 if isinstance(x,list):return [exact_payload(v)for v in x]
 return x

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--rebuild',action='store_true');args=p.parse_args()
 provenance=ROOT/'PROVENANCE.json'
 if provenance.exists():
  for rel,digest in json.loads(provenance.read_text())['input_sha256'].items():
   if hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()!=digest:raise RuntimeError(f'input hash mismatch: {rel}')
 work=ROOT/'recomputed';work.mkdir(exist_ok=True);shutil.copytree(ROOT/'input',work/'input',dirs_exist_ok=True)
 for f in SCRIPTS:shutil.copy2(ROOT/f,work/f)
 for name in['minus','plus']:
  for suffix in['hnf','o-basis','reduced-o-basis']:shutil.copy2(ROOT/f'{name}.{suffix}',work/f'{name}.{suffix}')
 if args.rebuild:
  for f in['row_hnf.cpp','ok_basis.cpp','reduce_ok.cpp']:shutil.copy2(ROOT/f,work/f)
  for executable in['row_hnf','ok_basis','reduce_ok']:
   run(['g++','-O3','-std=c++17',executable+'.cpp','-lgmpxx','-lgmp','-o',executable],work)
 for name in['minus','plus']:
  if args.rebuild:
   prepare_hnf(work,name);run([work/'row_hnf',name+'.hnf-input',name+'.hnf'],work)
  run([sys.executable,'kernel_lattice.py',name],work)
  if args.rebuild:
   prepare_module(work,name);run([work/'ok_basis',name+'.module-input',name+'.o-basis'],work)
  run([sys.executable,'verify_ok.py',name],work)
  if args.rebuild:run([work/'reduce_ok',name+'.o-basis',name+'.reduced-o-basis'],work)
  run([sys.executable,'verify_reduction.py',name],work)
 run([sys.executable,'transfer_check.py'],work)
 names=[f'{name}.{suffix}.json'for name in['minus','plus']for suffix in['kernel','ok_verified','reduced_verified']]+['transfer_results.json']
 for f in names:
  x=json.loads((ROOT/f).read_text());y=json.loads((work/f).read_text())
  if exact_payload(x)!=exact_payload(y):raise RuntimeError(f'certificate mismatch: {f}')
 (work/'verification_summary.json').write_text(json.dumps({'all_exact_fields_match':True,'certificate_files':names,'rebuilt_bases':args.rebuild},indent=2)+'\n')
 print('All integer, ideal, lattice, field-ratio and transfer certificates match. Frozen inputs unchanged.')
if __name__=='__main__':main()
