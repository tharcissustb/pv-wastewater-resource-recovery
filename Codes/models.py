"""Deterministic engineering screens; no calibrated PV predictions."""
import math

def nonnegative(*values):
    if any(not math.isfinite(v) or v < 0 for v in values):
        raise ValueError('Expected finite nonnegative quantities')

def fraction(v):
    nonnegative(v)
    if v > 1: raise ValueError('Expected fraction in [0,1]')

def donor(M, B, x):
    nonnegative(M,B); fraction(x)
    d0=max(0,B-M); dx=max(0,B-(1-x)*M)
    return d0,dx, min(x*M,max(0,B-(1-x)*M))

def allocation(M,B,x,f,e=1,q=0,h=0,aux=0,H=9.9722,eta=.35,k=.35):
    """aux and h are incremental quantities for this scenario, not fixed partial-diversion laws.
    q in kWh/kg purchased COD, h in kWh-equivalent; aux in kWh.
    """
    nonnegative(M,B,e,q,H,k); fraction(x); fraction(f); fraction(eta)
    if e==0 or not all(math.isfinite(v) for v in (h,aux)): raise ValueError('Invalid cost or donor factor')
    if x==0 and (aux!=0 or h!=0): raise ValueError('Reference increments must be zero at x=0')
    d0,dx,dd=donor(M,B,x); A=k*x*M*H*eta; methane=k*f*x*M
    energy=A*f-aux; purchased=e*dd; value=energy-q*purchased-h
    return dict(d0=d0,dx=dx,delta_d=dd,purchased=purchased,methane=methane,gross=A*f,energy=energy,value=value,q_star=(energy-h)/purchased if purchased>0 else None,f_star=(aux+q*purchased+h)/A if A>0 else None)

def fluoride(product, purity, ipv, iext, s0, s1):
    """Selected CaF2 phase only; other outlets inferred by closure, not measured."""
    nonnegative(product,ipv,iext,s0,s1); fraction(purity)
    factor=2*18.998403163/(40.078+2*18.998403163)
    op=product*purity*factor; other=ipv+iext+s0-op-s1
    if other < -1e-10: raise ValueError('Infeasible element balance')
    lo=max(0,op-iext-s0); hi=min(op,ipv)
    return dict(factor=factor,phase_f=op,other_outlets=max(0,other),lower=lo,upper=hi,recovery_lower=lo/ipv if ipv else None,recovery_upper=hi/ipv if ipv else None)

def load(flow, concentration):
    nonnegative(flow,concentration); return flow*concentration/1000

def water(feed,uf,ro):
    nonnegative(feed); fraction(uf); fraction(ro)
    return dict(uf_reject=feed*(1-uf),ro_concentrate=feed*uf*(1-ro),ro_permeate=feed*uf*ro)

def concentration_factor(R,r):
    fraction(R); fraction(r)
    if R==1: raise ValueError('No concentrate at unit recovery')
    return (1-R*(1-r))/(1-R)
