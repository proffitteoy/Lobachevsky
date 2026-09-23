"""Reproduce corrected norm bookkeeping and the observed prime-block pattern."""
from explore import *
import mpmath as mp

def diagnostics():
    mp.mp.dps = 80
    s = mp.sqrt(3)
    xs = [288-168*s, 14310-8262*s]
    ys = [288+168*s, 14310+8262*s]
    alpha = [-mp.log(abs(x)/108) for x in xs]
    beta = [mp.log(y/108) for y in ys]
    t = alpha[0]/alpha[1]
    gain = min(alpha[0],t*alpha[1])-max(beta[0],t*beta[1])
    oldt=beta[0]/beta[1]
    values = dict(
        alpha=[str(x) for x in alpha], beta=[str(x) for x in beta],
        optimal_length_ratio=str(t), ideal_gain=str(gain),
        maximum_ideal_log_denominator_per_m=str(gain/2),
        conjugate_balancing_ratio=str(oldt),
        gain_at_conjugate_balancing_ratio=str(min(alpha[0],oldt*alpha[1])-beta[0]),
        conservative_convergence_bases_R100=[str((1+100*mp.mpf(9)/1540)**3*(abs(x)/100)**4) for x in xs],
        conditional_holonomy_disk_radii=[str(108/abs(xs[0])),str(108/ys[1])],
        disk_radius_product=str(108/abs(xs[0])*108/ys[1]),
        CONDITIONAL_raw_denominator_upper_rate=str(mp.mpf(5)-mp.pi/(2*s)+mp.mpf(3)/2*mp.log(3)),
        rate_status='conditional prediction only; prime-block congruence is not proved'
    )
    (O/'analytic_diagnostics.json').write_text(json.dumps(values,indent=2))
    records = list(csv.DictReader((O/'raw_denominators.csv').open()))
    count=0; extra=[]; failures=[]
    for r in records:
        n=int(r['n']); D=int(r['D_sum']); Dt=int(r['D_terms'])
        for p in primes(3*n):
            if p<=3 or p*p<=3*n: continue
            predicted=int(p<=n and 3*(n%p)<2*p)
            observed=vp(Dt,p)-vp(D,p)
            count+=1
            item=dict(case=int(r['case']),n=n,p=p,predicted_minimum_loss=predicted,observed_loss=observed)
            if observed < predicted: failures.append(item)
            if observed > predicted: extra.append(item)
    out=dict(tested_prime_cases=count,failures_of_minimum_loss=failures,
             extra_cancellations=extra, universal_congruence_proved=False)
    (O/'prime_block_diagnostics.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(out,indent=2))
    return values,out

if __name__=='__main__':diagnostics()
