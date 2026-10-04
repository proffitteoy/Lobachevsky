#!/usr/bin/env python3
"""One small actual case only: M=12, q=(1,-2), k=1. No scan."""
from fractions import Fraction
from hashlib import sha256
from math import lcm
from pathlib import Path
import json
import platform
import time
import sympy as sp
from actual_parity import (
    build_actual_parity, direct_internal_from_weight,
    exact_quadratic_positive_definite, joint_ideal_denominator,
    serialize_matrix, source_provenance,
)


def check_one():
    start = time.perf_counter()
    obj = build_actual_parity(12, (1, -2), 1)
    C = obj['field']
    N, s, t = len(obj['indices']), len(obj['boundary_indices']), len(obj['internal_indices'])
    assert (N, s, t) == (5, 3, 2)
    assert obj['C'] == 17 and obj['density_upper'] == 33 and obj['cutoff'] == 25
    assert str(C.psi.as_expr()) == 'x**2 - 3'
    T = obj['T_integer']
    assert abs(T.det()) == 1
    Enew = T*obj['E_period']*T.T
    assert Enew.rank() == s
    assert all(Enew[i, j] == 0 for i in range(N) for j in range(N) if i >= s or j >= s)
    assert abs(Enew[:s, :s].det()) == 1
    assert Enew[:s, :s]**2 == sp.eye(s)

    # Independent assembly from an honest polynomial W, not transformed A0.
    direct = direct_internal_from_weight(C, obj['W_coefficients'], obj['internal_indices'])
    assert direct == obj['interior']
    assert C.det(direct) == obj['Delta']
    assert C.det(obj['A0_hyperbola']) == obj['Gamma']
    assert obj['Gamma'] != C.z  # Exact observation for this case, not a relation assumption.

    # Displayed denominator cutoff actually clears every integral-basis coordinate.
    L = lcm(*range(1, obj['cutoff']+1))
    clear = L*L
    assert all((x*clear).denominator == 1 for row in obj['A0'] for z in row for x in C.cs(z))
    assert all((x*clear).denominator == 1 for row in direct for z in row for x in C.cs(z))
    joint = joint_ideal_denominator(C, obj['Gamma'], obj['Delta'])
    direct_smith = C.denominator(obj['quotient'])
    assert joint['quotient_denominator_ideal_norm'] == int(direct_smith['ideal_denominator_norm'])
    positivity = exact_quadratic_positive_definite(C, direct)

    # Stronger check of the analytically proven all-embedding bounds Href<=D<=132Href.
    inds = obj['internal_indices']
    Href = [[C.rat(Fraction(1, (1+C.h*(i+u))*(1+C.h*(j+v))))
             for u, v in inds] for i, j in inds]
    lower_difference = [[direct[i][j]-Href[i][j] for j in range(t)] for i in range(t)]
    upper_difference = [[C.rat(4*obj['density_upper'])*Href[i][j]-direct[i][j]
                         for j in range(t)] for i in range(t)]
    lower_check = exact_quadratic_positive_definite(C, lower_difference)
    upper_check = exact_quadratic_positive_definite(C, upper_difference)
    output = {
        'status': 'PASS', 'scope': 'One actual case, no hypothetical relation asserted and no id-smallness bound compared',
        'case': {'M': 12, 'q': [1, -2], 'k': 1},
        'field': {'defining_polynomial': str(C.psi.as_expr()), 'degree': C.r,
                  'integral_basis': ['1', 'theta'], 'theta': 'zeta_12+zeta_12^(-1)',
                  'source': source_provenance()},
        'density': {'C': obj['C'], 'lambda': obj['lambda'],
                    'U_bound_sum': str(obj['U_bound_sum']), 'all_embedding_interval': [1, obj['density_upper']]},
        'dimensions': {'full': N, 'boundary': s, 'internal': t},
        'exact_display_cutoff': obj['cutoff'],
        'monomial_indices': obj['indices'], 'boundary_indices': obj['boundary_indices'],
        'internal_indices': obj['internal_indices'],
        'unimodular_basis': T.tolist(), 'basis_determinant': int(T.det()),
        'period_matrix': obj['E_period'].tolist(), 'period_matrix_in_chain_basis': Enew.tolist(),
        'P_coefficients': [C.serial(v) for v in obj['P_coefficients']],
        'W_coefficients': [C.serial(v) for v in obj['W_coefficients']],
        'A0': serialize_matrix(C, obj['A0']), 'A0_chain_basis': serialize_matrix(C, obj['A0_hyperbola']),
        'direct_polynomial_internal': serialize_matrix(C, direct),
        'Gamma': C.serial(obj['Gamma']), 'Delta': C.serial(obj['Delta']), 'quotient': C.serial(obj['quotient']),
        'joint_ideal': {key: str(value) if isinstance(value, Fraction) else value for key, value in joint.items()},
        'independent_multiplication_smith_denominator': direct_smith,
        'internal_sylvester_all_embeddings': positivity,
        'reference_lower_difference_positive': lower_check,
        'reference_upper_difference_positive': upper_check,
        'checks': {'internal_polynomial_entries_equal': t*t, 'basis_unimodular': True,
                   'period_support_and_unit_boundary': True, 'determinant_congruence': True,
                   'cutoff_clears_every_entry': True, 'joint_hnf_matches_direct_smith': True,
                   'all_embedding_internal_positive': True, 'relation_assumed': False},
        'runtime_seconds': time.perf_counter()-start,
        'python': platform.python_version(), 'sympy': sp.__version__,
    }
    # SymPy integer values in displayed matrices are converted only for JSON.
    target = Path(__file__).with_name('actual_parity_m12_q1_minus2_k1.json')
    target.write_text(json.dumps(output, indent=2, default=lambda z: int(z))+'\n')
    print(json.dumps({'status': 'PASS', 'case': output['case'], 'seconds': output['runtime_seconds'],
                      'Gamma': output['Gamma'], 'Delta': output['Delta'],
                      'denominator_ideal_norm': str(joint['quotient_denominator_ideal_norm']),
                      'output': str(target)}))


if __name__ == '__main__':
    check_one()
