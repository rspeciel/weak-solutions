"""Seeded affine connected-cluster/exchange searches with full rank reoptimization."""
from random import Random
from affine import *

rng=Random(20261216)


def holes(J):
    # Complement of the interior of the union of retained triangles.
    V=stars(J)
    l=min(min(x,y) for x,y,_ in V)-1
    h=max(max(x,y) for x,y,_ in V)+1
    parent={}
    def find(v):
        if v not in parent:parent[v]=v
        while parent[v]!=v:
            parent[v]=parent[parent[v]]
            v=parent[v]
        return v
    for x in range(l,h+1):
        for y in range(l,h+1):
            for d in range(2):
                if (x,y,d) not in V:
                    a,b,c=tri(x,y,d)
                    u,v,w=find(a),find(b),find(c)
                    parent[u]=parent[v]=w
    return len(set(find(x) for x in parent))-1


def cluster(cell):
    cells={cell}
    for _ in range(rng.randrange(9)):
        x,y,d=rng.choice(sorted(cells))
        dx,dy=rng.choice([(0,0),(1,0),(0,-1)])
        cells.add((x+dx*(1-2*d),y+dy*(1-2*d),1-d))
    return frozenset().union(*(tri(*s) for s in cells))


def attempt(J,tag):
    cells=stars(J)
    varies=sorted(s for s in cells if tri(*s)-J)
    K=J
    if tag!=1:
        mode=rng.randrange(4)
        cell=rng.choice(sorted(cells) if mode==0 or tag==3 else varies)
        K=J-cluster(cell)
    if tag:
        K=K|cluster(rng.choice(varies))
    return frozenset(K)


def search():
    base=box(14)
    two=base-tri(2,2)-tri(10,10,1)
    four=two-tri(2,10)-tri(10,2,1)
    disk=frozenset((x,y) for x,y in base if (x-6.5)**2+(y-6.5)**2<48)
    pair=box(8)|{(x+10,y) for x,y in box(8)}
    starts=[base,disk,two,four,pair]
    scored={}
    def val(J):
        if J not in scored:
            cnt=holes(J)
            k,r=best(spectrum(J),len(stars(J))/2)
            scored[J]=(r,k,cnt)
        return scored[J]
    for seed in starts:
        J=seed
        first=val(J)
        target=first[-1]
        accepts=0
        for _ in range(20):
            top=J
            for i in range(14):
                K=attempt(J,i%4)
                if not K or K==J:continue
                r,k,c=val(K)
                if c>=target and r>val(top)[0]+1e-10:top=K
            if top!=J:
                accepts+=1
                J=top
        print(first,'to',val(J),'accepted',accepts)
    print('distinct',len(scored),'hole histogram',sorted(Counter(c for r,k,c in scored.values()).items()))
    for need in [0,1,2,4]:
        r,J=max(((r,J) for J,(r,k,c) in scored.items() if c>=need),key=lambda u:u[0])
        k=val(J)[1]
        rho=spectrum(J)[k-1]
        t=math.ceil((rho+1e-5)*1e6)/1e6
        print('at least',need,summarize(J),'T',t,'lost',sorted(base-J),'added',sorted(J-base))
    print('range',min(k for r,k,c in scored.values()),max(k for r,k,c in scored.values()))


if __name__=='__main__':
    search()
