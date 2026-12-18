"""Tensor-product conforming search. Diagnostic floating-point only."""
import math
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
import numpy as np


@lru_cache(None)
def local(p):
    # Exact Lagrange Gram matrices on [0,1], nodes i/p, integrated as polynomials.
    def basis(i):
        c=[F(1)]
        for j in range(p+1):
            if i==j:continue
            c=[(p*b-j*a)/(i-j) for a,b in zip(c+[F(0)],[F(0)]+c)]
        return c
    def product(a,b,d):
        return sum(x*y*(i*j if d else 1)/(i+j+1-2*d)
                   for i,x in enumerate(a) for j,y in enumerate(b) if min(i,j)>=d)
    pol=[basis(i) for i in range(p+1)]
    return tuple(np.array([[float(product(a,b,d)) for a in pol] for b in pol])
                 for d in (1,0))


@lru_cache(None)
def axis(n,p):
    kl,ml=local(p)
    k,m=(np.zeros((n*p+1,n*p+1)) for _ in range(2))
    for i in range(n):
        j=slice(p*i,p*i+p+1)
        k[j,j]+=kl
        m[j,j]+=ml
    k,m=k[1:-1,1:-1],m[1:-1,1:-1]
    w=np.linalg.inv(np.linalg.cholesky(m))
    lam,v=np.linalg.eigh(w @ k @ w.T)
    return lam,w.T @ v,k,m


def nodes(X,p):
    x,y,h,w=X
    return [(i,j) for i in range(p*x,p*(x+h)+1) for j in range(p*y,p*(y+w)+1)
            if i in (p*x,p*(x+h)) or j in (p*y,p*(y+w))]


def compression(n,p,E,blocks):
    lam,u,*_=axis(n,p)
    D=lam[:,None]+lam-E
    bnodes=[nodes(b,p) for b in blocks]
    a=np.array(sum(bnodes,[]))-1
    assert len(set(map(tuple,a)))==len(a) and 0<=a.min()<=a.max()<len(u)
    def products(t):
        vals,I=np.unique(t,return_inverse=True)
        x,y=np.tril_indices(len(vals))
        which=np.zeros((len(vals),len(vals)),dtype=int)
        which[x,y]=which[y,x]=np.arange(len(x))
        return u[vals[x]]*u[vals[y]],which[I[:,None],I]
    xp,ix=products(a[:,0])
    yp,iy=products(a[:,1])
    V=xp @ (1/D)
    del xp
    G=np.empty(ix.shape)
    for k in range(0,len(V),384):
        mask=(ix>=k)&(ix<k+384)
        tile=V[k:k+384] @ yp.T
        G[mask]=tile[(ix[mask]-k),iy[mask]]
        del tile
    assert np.max(np.abs(G-G.T))<1e-7
    I=np.repeat(np.arange(len(blocks)),[len(b) for b in bnodes])
    q=np.array([int(np.sum(axis(h,p)[0][:,None]+axis(w,p)[0]<E)) for x,y,h,w in blocks])
    return (G+G.T)/2,I,q,int(np.sum(D<0)),float(np.min(np.abs(D)))


def direct(n,p,E,blocks):
    _,_,k,m=axis(n,p)
    A=np.kron(k,m)+np.kron(m,k)-E*np.kron(m,m)
    I=np.ones((len(k),len(k)),bool)
    for x,y,h,w in blocks:
        I[p*x-1:p*(x+h),p*y-1:p*(y+w)]=False
    J=I.flatten()
    return int(np.sum(np.linalg.eigvalsh(A[np.ix_(J,J)])<0))


def test(n,p,E,blocks,all_masks=False):
    E=float(E)
    if n in (40,112):
        shell={40:1105,112:5525}[n]
        q=np.arange(1,n*p)**2
        i,j=np.where(q[:,None]+q==shell)
        lam=axis(n,p)[0]
        group=lam[i]+lam[j]
        print('square shell',shell,'size',len(group),'Ritz interval',
              round(float(group.min()),10),round(float(group.max()),10))
    for i,(x,y,h,w) in enumerate(blocks):
        assert 0<x<x+h<n and 0<y<y+w<n
        for a,b,c,d in blocks[:i]:
            assert x+h<a or y+w<b or a+c<x or b+d<y
    G,ids,q,host,gap=compression(n,p,E,blocks)
    hole_area=np.array([a*b for x,y,a,b in blocks])
    print('n,p,T',n,p,E,'host',host,'nearest pole',round(gap,9),
          'host score',round(4*math.pi*host/(E*n*n),9),'block counts',list(map(int,q)))
    singles={}
    cnt=0
    best=None
    best_full=None
    effects=[]
    ranks=[]
    tol=1e-10
    for size in range(1,len(blocks)+1):
        for S in combinations(range(len(blocks)),size):
            idx=list(S)
            paid=int(hole_area[idx].sum())
            budget=E*(n*n-paid)/(4*math.pi)
            # Every mode of the hole is lost even before charging the boundary.
            internal=int(q[idx].sum())
            if not all_masks and size>1 and budget>=host-internal:continue
            B=np.isin(ids,idx)
            vals=np.linalg.eigvalsh(G[np.ix_(B,B)])
            assert np.min(np.abs(vals))>1e-10
            interface=int(np.sum(vals<0))
            k=host-interface-internal
            if n<=8:
                assert k==direct(n,p,E,[blocks[i] for i in S])
            if size==1:singles[S[0]]=host-k
            else: effects.append(host-k-sum(singles[i] for i in S))
            if k>=budget: print('candidate',S,k,budget)
            if budget<host-internal and (not best_full or k/budget>best_full[0]+tol):
                best_full=(k/budget,S,k,paid,internal,interface)
            cnt+=1
            ranks.append(k)
            if not best or k/budget>best[0]+tol:
                best=(k/budget,S,k,paid,internal,interface)
    print('evaluated',cnt,'ranks',min(ranks),max(ranks),'loss interaction',
          (min(effects),max(effects)) if effects else None,'best evaluated',
          round(best[0],10),best[1:])
    if best_full: print('best passing filling test',round(best_full[0],10),best_full[1:])


if __name__=='__main__':
    test(8,3,F(49,10),[(1,1,1,1),(4,2,2,3),(2,6,1,1)],True)
    for n,p,t,h in [(40,4,F(341,50),3),(112,4,F(87,20),6)]:
        a=n//5
        b=(n-h)//2
        blocks=[(x,y,h,h) for x in (a,b,n-h-a) for y in (a,b,n-h-a)]
        test(n,p,t,blocks,True)
        h*=2
        a=n//8
        b=(n-h)//2
        blocks=[(x,y,h,h) for x in (a,b,n-h-a) for y in (a,b,n-h-a)]
        test(n,p,t,blocks)
