#!/usr/bin/env python3
"""Replay the exact auxiliary numbers and compare deterministic recorded hashes."""
from pathlib import Path
import json
import tensor_probe as tensor
from rectangular_components import dimension
from cotangent_probe import odd_matrix


def main():
    root=Path(__file__).resolve().parent
    recorded=json.loads((root/'recorded_results.json').read_text(encoding='utf-8'))
    for row in recorded['tensor_rows']:
        actual=tensor.run(row['k'],tuple(row['q']))
        if actual['exact_sha256']!=row['exact_sha256']:
            raise ArithmeticError(f"certificate mismatch: k={row['k']}, q={row['q']}")
    if dimension(105)!=9:
        raise ArithmeticError('rectangular nullity changed')
    if str(odd_matrix(21).det(method='domain-ge'))!='1653/14':
        raise ArithmeticError('actual K21 changed')
    if str(odd_matrix(105).det(method='domain-ge'))!='383377874079931951/10044216000':
        raise ArithmeticError('actual K105 changed')
    print('14 exact auxiliary-number hashes, rectangular nullity, K21 and K105 determinants: PASS')

if __name__=='__main__':main()
