"""Finite diagnostics for the reflected-cell comparison. Run with NumPy."""
from datetime import datetime,timezone
from fractions import Fraction as F
from itertools import product
import numpy as np
print(datetime.now(timezone.utc).isoformat())
def image(x,h,L,pad=0):
    return tuple((k*L+t if k%2==0 else (k+1)*L-t)+2*pad*k for t,k in zip(x,h))
def norm2(x,y):
    return sum((a-b)**2 for a,b in zip(x,y))
def energy_test(d):
    L=F(17,3)
    a=F(7,4)
    points=[tuple(F((j+7*i)%53+1,10) for i in range(d)) for j in (1,17,39)]
    z=(0,)*d
    nn=0
    for h in product(range(-3,4),repeat=d):
        if h==z: continue
        k=tuple(-v if v%2==0 else v for v in h)
        for x in points:
            for y in points:
                yh=image(y,h,L); yp=image(y,h,L,a)
                assert image(yh,k,L)==y
                assert image(yp,k,L,a)==y
                assert norm2(x,yh)==norm2(y,image(x,k,L))
                assert norm2(x,yp)>=norm2(x,yh) and norm2(x,yp)>=4*a*a
                assert norm2(yp,yh)==4*a*a*norm2(z,h)
                nn+=1
    return nn
print("exact reflected distances",sum(energy_test(d) for d in (1,2,3,4)))
# Neumann moments. a_n = integral_0^1 exp(i omega x) c_n cos(n pi x) dx.
idx=np.arange(2049)
def phi(x):
    return np.exp(0.5j*x)*np.sinc(x/(2*np.pi))
worst=0.0
tests=0
for w in np.r_[np.linspace(1e-5,12,51), np.pi*np.arange(13), np.maximum(0,np.pi*np.arange(13)-1.e-7)]:
    coeff=(phi(w+np.pi*idx)+phi(w-np.pi*idx))/np.sqrt(2)
    coeff[0]/=np.sqrt(2)
    p=np.abs(coeff)**2
    assert p.sum()<=1+1.e-12
    assert p@((np.pi*idx)**2)<=w*w+1.e-11
    for s in (.01,.2,.49,.75,.999,1.5,1.9):
        exact=p@((idx*np.pi)**s)
        bound=min(w**s,w*w/np.pi**(2-s))
        assert exact<=bound+2.e-11
        if w>1.e-5:
            worst=max(worst,exact/bound)
        tests+=1
print("Neumann cutoff lower sums",tests,"max ratio",worst)
print(datetime.now(timezone.utc).isoformat())
