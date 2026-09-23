"""Run all experiments in a chosen output directory without network access."""
import argparse
import os
from pathlib import Path

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'results')
    parser.add_argument('--quick',action='store_true',help='Small verification in the chosen output directory.')
    args=parser.parse_args()
    os.environ['N12_OUTPUT_DIR']=str(args.output.resolve())
    from explore import raw
    from pade import experiment
    from final_experiments import final_hp
    from diagnostics import diagnostics
    raw(30 if args.quick else 300)
    experiment([1,2,3] if args.quick else [1,2,3,4,5,6,8,10,12,15,20])
    final_hp(5 if args.quick else 50)
    diagnostics()
    print(f'Completed. Results: {args.output.resolve()}')

if __name__=='__main__':main()
