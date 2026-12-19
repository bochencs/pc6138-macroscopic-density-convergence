"""Independent checks for (5), (15)-(24). Python 3, NumPy and SciPy.
The manuscript proves the integral identities. Floating point checks are diagnostics.
"""
from fractions import Fraction as F
from math import pi,prod,gamma,cos,sin,sqrt,acos,log
import numpy as np
from scipy.integrate import quad
from scipy.special import beta,betainc,roots_jacobi,roots_legendre
from scipy.optimize import brentq

def basic():
    # d B(d, 1-s) = product_{j<=d} j/(j-s).
    s=F(1,5)
    h=prod(j/(j-s) for j in range(1,4))
    assert h==F(125,84) and h**5<16
    for d in range(1,129):
        a=F(1,4*d)
        b=prod(j/(j-a) for j in range(1,d+1))
        assert b**4<8 # b < 2^(3/4) <= 2^(1-a)
    # pi>3.14, pi^2<10, cos(x)>=1-x^2/2.
    for d,v in [(2,F(314,100)),(3,F(4*314,300))]:
        assert (1-F(10,5000))**2*v*F(495,1000)**d>F(1,2)
    print("PASS exact d=3 s=1/5, small-s examples in d=1..128, two Fourier bump bounds")

def integral(f,a,b):
    return quad(f,a,b,epsabs=2e-11,epsrel=5e-12,limit=320)[0]

class Profile:
    def __init__(self,d,s):
        self.d=d
        self.s=s
        p=self.p=s/2
        self.q=s/d
        self.V=pi**(d/2)/gamma(1+d/2)
        self.sigma=d*self.V
        self.k=self.sigma/s
        self.A=self.sigma*beta(d/2,1+p)/2
        self.b=sin(pi*p)/(pi*p)
        self.D=(2**(-s)*gamma(1+d/2)*gamma((1-s)/2)/
                 (sqrt(pi)*gamma(1+(d-s)/2)))
        self.H=2**(1+s)*sqrt(pi)*gamma((d-s)/2)/(gamma(d/2)*gamma((1-s)/2))
        assert abs(2/((1-self.q)*self.D)-self.H)<2e-13
        self.E0=self.V*self.k*self.D
        # Integrate the length of the complete unit-ball chords in angular coordinates.
        if d==1:
            D=2**(-s)/(1-s)
        else:
            D=2**(1-s)/((1-s)*self.V)*(
             2*pi**((d-1)/2)/gamma((d-1)/2))*integral(
              lambda a:sin(a)**(d-2)*cos(a)**(2-s),0,pi/2)
        assert abs(D/self.D-1)<3e-12
    def U(self,z,t):
        if z>=1:return 0.
        if z>=t:return 1.
        return 1.+self.b*((t-z)/(1-t))**self.p-betainc(self.p,1-self.p,(t-z)/(1-z))
    def Mprime(self,t):
        return self.b*self.p*self.A*t**(self.p+self.d/2)/(1-t)**(1+self.p)
    def c(self,t):return self.k/(1-t)**self.p
    def M(self,t):return self.V+integral(self.Mprime,0,t)
    def E(self,t):return self.E0+2*integral(lambda v:self.c(v)*self.Mprime(v),0,t)
    def derivative_sign(self,t):return 2*self.c(t)*self.M(t)-(1-self.q)*self.E(t)
    def solve(self):
        return (0. if self.derivative_sign(0)>=0 else
                brentq(self.derivative_sign,0,.98,xtol=3e-14))
    def radial_mass(self,t):
        return self.V+self.sigma*integral(lambda r:(self.U(r*r,t)-1)*r**(self.d-1),0,sqrt(t))
    def test(self):
        d,s,p=self.d,self.s,self.p
        t=self.solve()
        assert (t==0)==(self.H>=1)
        if t:
            assert abs(self.derivative_sign(t))<1.e-9
        if d==3:assert abs(self.H-2**(1+s)*(1-s))<1e-14
        grid=sorted(set([0,t,.15,.3,.6,.8,.9]))
        m=self.M(t)
        val=self.E(t)/m**(1-self.q)
        for a in grid:
            assert self.E(a)/self.M(a)**(1-self.q)>=val-1e-9
            assert abs(self.radial_mass(a)-self.M(a))<2.e-9
            for z in (0.,.2*a,.9*a,.81):
                ans=1+self.b*p*integral(lambda v:(v-z)**p/(1-v)**(p+1),z,max(a,z))
                assert abs(self.U(z,a)-ans)<1e-10
        print(f"d={d} s={s:.3f} H={self.H:.10f} t*={t:.10f} height/theta={self.U(0,t):.10f} r*theta^(1/d)={m**(-1/d):.10f} I/theta^(1+q)={val:.10f}")

    def directions(self,n):
        if self.d==1:return np.array([-1.,1.]),np.ones(2)/2
        alpha=(self.d-3)/2
        nodes,weights=roots_jacobi(n,alpha,alpha)
        return nodes,weights/weights.sum()

    def direct_L(self,r,t,n=80):
        """Integrate directional increments by parts along rays, integrating out
        the discontinuity at the outer boundary. No use of (19), (20) or (23).
        """
        s,p=self.s,self.p
        u,wt=self.directions(n)
        end=np.sqrt(1-r*r+(r*u)**2)-r*u
        # On the core the radial derivative in z is
        # -bp*((t-z)/(1-t))**p/(1-z). Gauss-Jacobi at the ray endpoints.
        z=r*r
        ans=end**(-s)
        if z<t:
            h=np.sqrt(t-z+(r*u)**2)
            hi=h-r*u
            lo=-h-r*u
            x,w=roots_jacobi(n,p,-s)
            a=hi[:,None]*(1+x)/2
            z1=z+2*r*u[:,None]*a+a*a
            vals=((a-lo[:,None])**p*(a+r*u[:,None])/(1-z1))@w
            ans+=2*self.b*p/(1-t)**p*(hi/2)**(1+p-s)*vals
        elif t:
            # Only rays that hit the core cross it twice.
            hit=(u<0)&((r*u)**2>z-t)
            v=u[hit]
            h=np.sqrt(t-z+(r*v)**2)
            x,w=roots_jacobi(n,p,p)
            a=h[:,None]*x-r*v[:,None]
            z1=z+2*r*v[:,None]*a+a*a
            vals=(a**(-s)*(a+r*v[:,None])/(1-z1))@w
            ans[hit]+=2*self.b*p/(1-t)**p*h**(1+2*p)*vals
        return self.k*(wt@ans)

    def residuals(self):
        a=0.;lower=float("inf")
        for t in (.06,.31,.73):
            for u in (0.,.3,.7,.95):
                a=max(a,abs(self.direct_L(sqrt(t)*u,t)/self.c(t)-1))
            for u in (.25,.5,.9):
                lower=min(lower,self.direct_L(sqrt(t+(1-t)*u),t)/self.c(t)-1)
        assert a<2e-9 and lower>0,(self.d,self.s,a,lower)
        return a,lower

if __name__=="__main__":
    basic()
    tests=[]
    for d in (1,2,3,4,8):
        for s in (.2,.5,.75,.9):
            item=Profile(d,s)
            item.test()
            tests.append(item.residuals())
    print("PASS 20 independent chord integrals, mass, profile and optimum checks")
    print("PASS 240 core residuals, max absolute relative error %.3g"%max(a for a,b in tests))
    print("PASS 180 shell inequalities, min relative slack %.3g"%min(b for a,b in tests))
    print("s_c(3) = %.12f"%brentq(lambda s:2**(1+s)*(1-s)-1,.5,.75))
