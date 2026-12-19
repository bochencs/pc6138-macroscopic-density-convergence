"""One-dimensional test where exact discrete energies are available.
Also checks the rescaling and the scale error exponents in higher dimensions.
"""
from fractions import Fraction as F
from math import isclose
from flint import arb,ctx
ctx.prec=192
for num in (1,2,5,9):
    s=arb(num)/10
    bulk=(1+s).zeta()
    predicted=1/(s*(1-s))
    for n in (8,16,64,256,1024,4096):
        # Ordered sites of mutual distance >=1 satisfy x[i+j]-x[i]>=j,
        # attained simultaneously by the consecutive integers.
        finite=sum((n-k)*arb(k)**(-1-s) for k in range(1,n))
        cost=n*bulk-finite
        h=(1+s).zeta(n)
        assert (cost-n*h-sum(arb(k)**(-s) for k in range(1,n))).contains(0)
        # Integral test for the tail and the truncated decreasing power sum.
        assert n*h>n**(1-s)/s
        assert n*h<n**(1-s)/s+n**(-s)
        # After subtracting the proposed leading term the error is bounded by a constant.
        assert abs(cost-n**(1-s)*predicted)<1/(1-s)+1
    print('PASS s =',num,'/ 10  N = 4096 normalized cost',cost/n**(1-s),
          'limit',predicted)
count=0
for d in range(1,9):
    for gap in [F(1,3),F(1,2),F(1),F(3,2),F(9)]:
        beta=min(F(1),gap)/2
        for div in [2,5,8]:
            s=beta/div
            L=(s/beta+1)/2
            r=(L+1)/2
            assert 0<s<beta<min(1,gap) and beta*L>s and L<r<1
            p=d+gap
            # Exact exponents in lambda, the natural length scale.
            assert F(1,gap-s)*(d+s-p)==-1
            assert -2*d+2*d-(d+s)==-d-s
            for A,B in [(2,1),(1,7),(4,11)]:
                lam=(A*float(s)/B)**(1/float(gap-s))
                for x in [1.1,2.1,4.3]:
                    left=A*(lam*x)**(-float(p))-B*(lam*x)**(-float(d+s))
                    right=B*lam**(-float(d+s))*(x**(-float(p))/float(s)-x**(-float(d+s)))
                    assert isclose(left,right,rel_tol=1.e-10,abs_tol=1.e-12)
                    count+=1
print('PASS normalization and admissible scale inequalities',count)

