"""Independent ball arithmetical test for PC6138, DENSITY.md §§4 and 5."""
from flint import arb,ctx
from datetime import datetime,timezone
ctx.prec=176
pi=arb.pi()
print(datetime.now(timezone.utc).isoformat())
for d in (2,3):
    x=arb(d)/2
    V=pi**x/(1+x).gamma()
    g=(pi/50).cos()**2*(arb(495)/1000)**d*V
    assert g>arb(1)/2
    print("d",d,"lower",g)
    for s in (arb(1)/2, arb(3)/4, arb(9)/10):
        p=s/2
        k=d*V/s
        q=s/d
        b=(pi*p).sin()/(pi*p)
        A=V*(x+1).gamma()*(p+1).gamma()/(x+p+1).gamma()
        D=2**(-s)*(x+1).gamma()*(arb(1)/2-p).gamma()/pi.sqrt()/(1+x-p).gamma()
        H=2**(1+s)*pi.sqrt()*(x-p).gamma()/x.gamma()/(arb(1)/2-p).gamma()
        assert (2/D/(1-q)-H).contains(0)
        if H>1:
            print("s",s,"H",H,"constant profile")
            continue
        assert H<1
        def G(t):
            M=V+b*p*A*t.beta_lower(1+p+x,-p)
            E=V*k*D+2*b*p*A*k*t.beta_lower(1+p+x,-2*p)
            return 2*k*(1-t)**(-p)*M-(1-q)*E
        lo=arb(0)
        hi=arb(1)
        for _ in range(55):
            t=(lo+hi)/2
            v=G(t)
            if v>0:hi=t
            else:
                assert v<0
                lo=t
        assert G(lo)<0<G(hi)
        U=lambda t:1+b*p*t.beta_lower(1+p,-p)
        print("s",s,"H",H,"root",lo,hi,"heights",U(lo),U(hi))
print(datetime.now(timezone.utc).isoformat())
