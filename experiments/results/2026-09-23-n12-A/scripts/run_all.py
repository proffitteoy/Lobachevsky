#!/usr/bin/env python3
"""Reproduce the delivered finite experiments; no network access required."""
from __future__ import annotations
import argparse,json,subprocess,sys,time
from pathlib import Path


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Small functional checks only; does not reproduce the full evidence scope.')
    parser.add_argument('--output',default='reproduced_results')
    args=parser.parse_args();output=Path(args.output).resolve();output.mkdir(parents=True,exist_ok=True)
    scripts=Path(__file__).resolve().parent;start=time.monotonic()
    orders=','.join(map(str,range(1,51))) if not args.quick else '1,2,3'
    jobs=[('attack_a.py',['--orders',orders]),
          ('unit_bridge.py',[]),
          ('shared_parameter.py',['--orders','1,2' if args.quick else '1,2,3,4,5,6,8,10,12']),
          ('norm_anchored.py',['--orders','1,2' if args.quick else '1,2,3,4,5,6,8,10']),
          ('pole_recurrence.py',['--max-order','20' if args.quick else '150']),
          ('direct_type_i.py',['--cases','4:6,4:8'])]
    if not args.quick:jobs.append(('validate_results.py',[]))
    for script,flags in jobs:
        print(f'Running {script}',flush=True)
        subprocess.run([sys.executable,str(scripts/script),*flags,'--output',str(output)],check=True)
    (output/'run_summary.json').write_text(json.dumps({
        'mode':'quick' if args.quick else 'full',
        'scripts_completed':[name for name,_ in jobs],
        'all_subprocesses_passed':True,
        'seconds':round(time.monotonic()-start,3),
        'ratio_irrationality_proved':False},indent=2))

if __name__=='__main__':main()
