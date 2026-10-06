"""Synchronously rebuild one NON-INTERVAL diagnostic run, preserving frozen outputs."""
from __future__ import annotations
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SETTINGS={'low':(128,1280,300),'high':(176,1792,400)}
def sha(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()

def main()->None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--case',choices=['raw','paired'],required=True)
    ap.add_argument('--setting',choices=list(SETTINGS),required=True)
    ap.add_argument('--steps-per-call',type=int,default=60)
    args=ap.parse_args()
    if not 1<=args.steps_per_call<=1000:ap.error('steps-per-call must be between 1 and 1000')
    compiler=shutil.which('g++')
    if not compiler:raise SystemExit('A C++17 compiler (g++) and GMP development headers/libraries are required.')
    output=ROOT/'recomputed'/f'{args.case}_{args.setting}';output.mkdir(parents=True,exist_ok=True)
    model=ROOT/'models'/('xi_1_3_d8'+('_paired'if args.case=='paired'else'')+'.ode')
    order,bits,terms=SETTINGS[args.setting]
    meta={'case':args.case,'setting':args.setting,'order':order,'bits':bits,'local_terms':terms,
          'model_sha256':sha(model),'source_sha256':sha(ROOT/'transport.cpp'),
          'status':'NON_INTERVAL_NUMERICS_NOT_A_PROOF'}
    metadata=output/'configuration.json'
    if metadata.exists() and json.loads(metadata.read_text())!=meta:
        raise SystemExit('Checkpoint configuration/hash mismatch. Preserve the old directory and select a fresh output directory.')
    metadata.write_text(json.dumps(meta,indent=2)+'\n')
    executable=output/'transport'
    subprocess.run([compiler,'-O2','-std=c++17',str(ROOT/'transport.cpp'),'-lgmpxx','-lgmp','-o',str(executable)],check=True)
    checkpoint=output/'checkpoint';stdout=output/'output.txt';stderr=output/'run.log'
    command=[str(executable),str(model),str(order),str(bits),str(terms),str(checkpoint),str(args.steps_per_call)]
    if checkpoint.exists() and checkpoint.read_text().split()[0]=='17':
        if not stdout.exists() or 'STEPS 267'not in stdout.read_text():
            raise SystemExit('Final checkpoint found, but complete output is missing; refusing a false success.')
        print('Existing completed diagnostic output:',stdout);return
    while True:
        with stdout.open('ab')as out,stderr.open('ab')as err:
            result=subprocess.run(command,stdout=out,stderr=err)
        if result.returncode==0:break
        if result.returncode!=2:
            raise SystemExit(f'Transport failed with exit code {result.returncode}; see {stderr}')
        if not checkpoint.exists():raise SystemExit('Checkpoint exit without a checkpoint file.')
        phase,steps=checkpoint.read_text().split()[:2]
        print(f'Saved diagnostic checkpoint: phase {phase}, steps {steps}',flush=True)
    if 'STEPS 267'not in stdout.read_text():raise SystemExit('No completed-run marker found.')
    print('Completed NON-INTERVAL diagnostic output:',stdout)
    print('This is not a rigorous nonzero certificate or a proof of the conjecture.')

if __name__=='__main__':main()
