"""Exact floor-sum verification of section 9; no floating point."""

from math import gcd
from pathlib import Path
import json
import platform


def sign(N, p, q, b):
    S = sum(a*qa for a,qa in q.items())
    exponent = S*((b*b-1)//8+p*((b-1)//2))
    exponent += sum(a*qa*sum((b*a*(2*k-1))//(2*N*p)
                            for k in range(1,p+1))
                    for a,qa in q.items())
    return 1 if exponent % 2 == 0 else -1


def run(N,n,p,q):
    conductor = 2*n*N*p
    S = sum(a*qa for a,qa in q.items())
    representatives = [b for b in range(1,conductor//2) if gcd(b,conductor)==1]
    signs = {b:sign(N,p,q,b) for b in representatives}
    tau = 1+2*N*p
    assert gcd(tau,conductor)==1
    for b,s in signs.items():
        assert sign(N,p,q,conductor-b)==s
        if N%4==0 and S%2:
            assert sign(N,p,q,b*tau % conductor)==-s
    negative = sum(s<0 for s in signs.values())
    if N%4==0 and S%2:
        assert negative*2==len(signs)
    return {"N":N,"n":n,"p":p,"q":q,"S":S,
            "real_embeddings":len(signs),"positive":len(signs)-negative,
            "negative":negative,"half_negative_theorem_applies":N%4==0 and S%2!=0,
            "exact_conjugation_and_signature_checks":"passed"}


def main():
    cases = [(4,2,3,{1:1}),(4,4,7,{1:1}),
             (8,2,5,{1:1,3:-1}),(8,4,7,{1:2,3:-1}),
             (12,4,7,{1:1,5:-1}),(12,4,7,{1:1,5:-2}),
             (12,4,193,{1:1,5:-2}),(10,2,7,{1:1,3:-1}),
             (6,2,5,{1:1})]
    output={"python":platform.python_version(),"arithmetic":"exact integer floor sums",
            "cases":[run(*case) for case in cases],
            "volume_zero_assumed_in_tests":False}
    path=Path(__file__).with_name("signature-results.json")
    if path.exists():
        raise FileExistsError(path)
    path.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(output,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
