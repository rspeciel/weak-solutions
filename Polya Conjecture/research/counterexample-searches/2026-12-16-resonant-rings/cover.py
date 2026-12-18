"""Exact enclosure of upper counts on disk rings. Python 3.9+, no external libraries."""
from math import isqrt
from functools import lru_cache

assert __debug__
P = 1 << 672
B = 1 << 100
LO = 1 << 100  # stopping tolerance in units 1/P
def scl(x,n):
    a,b=x[0]*n,x[1]*n
    return (a,b) if n>=0 else (b,a)
def add(x,y): return x[0]+y[0],x[1]+y[1]
def sub(x,y): return x[0]-y[1],x[1]-y[0]
def mul(x,y,Q=P):
    a,b=x;c,d=y
    t=a*c,a*d,b*c,b*d
    return min(t)//Q,-((-max(t))//Q)
def div(x,y,Q=P):
    a,b=x;c,d=y
    assert c*d>0
    a*=Q;b*=Q
    return min(a//c,a//d,b//c,b//d),-min(-a//c,-a//d,-b//c,-b//d)
def over(x,d):
    assert d>0
    return x[0]//d,-((-x[1])//d)
def num(n,d=1): return over((n*P,n*P),d)
def widen(x,a): return x[0]-a,x[1]+a
def shrink(x): return over(x,P//B)
def size(x): return max(abs(x[0]),abs(x[1]))
ONE=num(1)
ZERO=(0,0)
def atan_inv(n):
    s=ZERO
    d=n
    for i in range(400):
        t=num(1,(2*i+1)*d)
        if size(t)<LO: return widen(s,size(t))
        s=add(s,t) if i%2==0 else sub(s,t)
        d*=n*n
    raise AssertionError
PI=sub(scl(atan_inv(5),16),scl(atan_inv(239),4))
@lru_cache(None)
def cospi_raw(i,s):
    assert 0<=i<=s and s>0
    x=over(scl(PI,i),s)
    u=mul(x,x)
    tot=t=ONE
    for k in range(1,301):
        t=over(mul(t,u),2*k*(2*k-1))
        if k>3 and size(t)<LO: return widen(tot,size(t))
        tot=add(tot,t) if k%2==0 else sub(tot,t)
    raise AssertionError
def cospi(i,s):
    i%=2*s
    return cospi_raw(min(i,2*s-i),s)
def logcore(x):
    y=div(sub(x,ONE),add(x,ONE))
    y2=mul(y,y)
    assert y2[1]*4<P
    t=y;res=ZERO
    for k in range(600):
        term=over(t,2*k+1)
        if size(term)<LO: return widen(scl(res,2),3*size(term))
        res=add(res,term)
        t=mul(t,y2)
    raise AssertionError
LOG2=logcore(num(2))
def log(x):
    assert x[0]>0
    m=x[0].bit_length()-P.bit_length()
    y=over(x,1<<m) if m>=0 else scl(x,1<<(-m))
    return add(logcore(y),scl(LOG2,m))

# Z_m = pi/2 Y_m - EulerGamma J_m.  Differentiate the order-zero series.
def bessel(x,n):
    assert 0<x[0]<=x[1]<=160*P and n>=1
    half=over(x,2)
    u=mul(half,half)
    t=j0=ONE
    h=dj=v=dv=ZERO
    for k in range(1,800):
        t=over(mul(t,u),k*k)
        h=add(h,num(1,k))
        if k>=200 and size(t)<LO:
            assert u[1]*5<=k*k*P
            # tail: unsigned J0 terms from k sum to at most 2*|t|.
            # J0 derivative and both harmonic sums before division by x
            # have multipliers at most 2*l*l, with ratio <1/2 thereafter.
            j0=widen(j0,2*size(t))
            e=4*k*k*size(t)
            dj=widen(dj,e);v=widen(v,e);dv=widen(dv,e)
            break
        f=scl(t,(-1 if k%2 else 1))
        j0=add(j0,f);dj=add(dj,scl(f,2*k))
        w=mul(f,h);v=add(v,w);dv=add(dv,scl(w,2*k))
    else: raise AssertionError
    l=log(half)
    j1=div(scl(dj,-1),x)
    z0=sub(mul(l,j0),v)
    z1=add(mul(l,j1),div(sub(dv,j0),x))
    j=[j0,j1];z=[z0,z1]
    q=div(num(2),x)
    for i in range(1,n):
        p=scl(q,i)
        j.append(sub(mul(p,j[-1]),j[-2]))
        z.append(sub(mul(p,z[-1]),z[-2]))
    return j,z
def order(u,l):
    return u[abs(l)] if l>=0 or l%2==0 else scl(u[-l],-1)
def disk(x,n):
    assert n*P>=x[1]
    j,z=bessel(x,n+1)
    assert all(a*b>0 for a,b in j)
    assert j[-1][0]>0
    # interlacing of consecutive orders
    count=sum((2*l+1) for l in range(n+1) if j[l][0]*j[l+1][0]<0)
    return count,j,z

def negative(mat,diagonal):
    # Symmetric interval elimination. All intervals here are scaled by B.
    a=[r[:] for r in mat]
    d=len(a)
    for i in range(d): a[i][i]=add(a[i][i],diagonal[i])
    result=0
    for i in range(d):
        v=a[i][i]
        if v[1]<0:result+=1
        else:assert v[0]>0, ('uncertain pivot',i,v)
        for j in range(i+1,d):
            f=div(a[i][j],v,B)
            for k in range(j,d):
                a[j][k]=sub(a[j][k],mul(f,a[i][k],B))
    return result

S=36
L=80
M=5
D=2*M+1
R=78
NR,J0,Z0=disk(num(R),L)
assert NR==1487
for endpoint,expected in ((77500,1458),(77566,1462),(77766,1483)):
    assert disk(num(endpoint,1000),L)[0] == expected
assert Z0[L+1][1]<Z0[L][0] and Z0[L][1]<0
outer=[shrink(div(Z0[i],J0[i])) for i in range(L+1)]
sine=cospi(S//2-1,S)
assert sine[1]*10000<872*P

weights=[1 if p==0 or 2*p==S else 2 for p in range(S//2+1)]
def orbit(r):
    jr,_=bessel(r,L+M)
    jr=list(map(shrink,jr))
    out=[[[ZERO]*D for i in range(D)] for p in range(S//2+1)]
    for q in range(1,S//2+1):
        d=mul(scl(r,2),cospi(S//2-q,S))
        _,z=bessel(d,2*M)
        z=[shrink(scl(x,-weights[q])) for x in z]
        for p,block in enumerate(out):
            for i in range(D):
                m=i-M
                for j in range(i,D):
                    n=j-M
                    phase=(2*p-m-n)*q-(n-m)*(S//2)
                    block[i][j]=add(block[i][j],mul(z[n-m],shrink(cospi(phase,S)),B))
    for l in range(-L,L+1):
        p=l%S
        if p>S//2:continue
        block=out[p]
        y=scl(outer[abs(l)],S)
        for i in range(D):
            t=mul(y,order(jr,l-i+M),B)
            for j in range(i,D):
                block[i][j]=add(block[i][j],mul(t,order(jr,l-j+M),B))
    return out

@lru_cache(None)
def local(b):
    k,j,z=disk(b,8)
    return k,[shrink(div(scl(z[abs(m)],-1),j[abs(m)])) for m in range(-M,M+1)]
def check(r0,b0,mat):
    assert (r0+b0)<R*1000 and r0*sine[0]>b0*P and b0>0
    k,diagonal=local(num(b0,1000))
    return S*k+sum(w*negative(m,diagonal) for m,w in zip(mat,weights))

def run():
    # All lengths below in thousandths. Half-width 250, disorder allowance 80.
    # |U|/(4 pi) >= (77.5^2-36 a^2)/4.
    # For a below amin the empty disk bound already gives strictness.
    W=250; H=80; radii=[];count=0
    def strict_cap(loss):
        return isqrt((77500**2-4000000*(NR-loss)-1)//S)
    amin=strict_cap(0)
    for r0 in range(W,R*1000,2*W):
        cap=min(R*1000-r0+W,((r0+W)*872+9999)//10000)
        if cap<=amin:continue
        mat=orbit(num(r0,1000))
        x=amin
        records=[]
        while x<cap:
            b=x-W-H
            loss=check(r0,b,mat)
            nxt=strict_cap(loss)
            assert nxt>x,(r0,x,b,loss,nxt,cap)
            records.append((x,b,loss,nxt))
            x=nxt
            count+=1
        radii.append((r0,records))
    print('PASS center bins',len(radii),'tests',count,'base',amin,
          'minimum progress',min(y-x for r,rr in radii for x,b,v,y in rr))
    print('last bins',radii[-12:-10])
if __name__=='__main__': run()

