"""Exact four-center optimization at integral boundary plus C, with direct small-n audit."""
from itertools import combinations,product
from math import comb,prod
from functools import lru_cache

pairs=list(combinations(range(4),2))
dirs=((1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1))
def comps(t,k):
    if k==1:
        yield (t,)
    else:
        for i in range(t+1):
            for tail in comps(t-i,k-1):
                yield (i,)+tail
def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

def types(n,k,C):
    for E in range(4*C+1):
        for es in comps(E,6):
            ds=tuple(k+e for e in es)
            if max(ds)>n:continue
            for z in range((4*C-E)//2+1):
                B=6*k+E-3*(n-z)
                U=n-z-B
                if min(U,B)<0:continue
                sums=[sum(d for d,p in zip(ds,pairs) if i in p)-U-2*B for i in range(4)]
                if any(x<0 or x%2 for x in sums):continue
                a=tuple(x//2 for x in sums)
                b=tuple(a[0]+a[i]+B-ds[i-1] for i in range(1,4))
                if min(b)<0 or sum(b)!=B:continue
                d={pair:q for pair,q in zip(pairs,ds)}
                if any(d[tuple(j for j in range(4) if j not in p)]!=sum(a[i] for i in range(4) if i not in p)+B-b[p[1]-1] for p in pairs if p[0]==0):continue
                yield z,a,b,E

def count(n,k,C,z,a,b,E):
    rr=(3*k-n)//2+C
    B=sum(b)
    tot=0
    for f0 in range(min(z,(4*C-E-2*z)//4)+1):
        budget=4*C-E-2*z-4*f0
        for f1 in range(budget//2+1):
            for f in comps(f1,4):
                ways=choose(z,f0)*prod(choose(ai,fi) for ai,fi in zip(a,f))
                if not ways:continue
                q=[2*(rr-ai-f0-f1+2*fi)-B for ai,fi in zip(a,f)]
                for slack in comps(budget-2*f1,4):
                    delta=[qi-2*si for qi,si in zip(q,slack)]
                    co=[sum(x*y for x,y in zip(delta,v)) for v in dirs]
                    if any(x%4 for x in co):continue
                    if any((bj+x//4)%2 for bj,x in zip(b,co)):continue
                    tot+=ways*prod(choose(bj,(bj+x//4)//2) for bj,x in zip(b,co))
    return tot

def brute(n,k,C,z,a,b,E):
    ds=[0]*4; at=0
    def put(rows,c):
        nonlocal at
        for j in rows:ds[j]|=((1<<c)-1)<<at
        at+=c
    put((),z)
    for j,c in enumerate(a):put((j,),c)
    for h,c in enumerate(b,1):put((0,h),c)
    assert at==n and min((ds[i]^ds[j]).bit_count() for i,j in pairs)>=k
    rad=(3*k-n)//2+C
    return sum(all((x^d).bit_count()<=rad for d in ds) for x in range(1<<n))

for n,k,C in [(10,6,0),(10,6,1),(14,8,0),(14,8,1),(16,10,1),(20,12,1),(40,24,1),(80,48,1),(160,96,1),(20,12,2),(40,24,2),(80,48,2),(160,96,2)]:
    a=n-3*k//2;b=2*k-n
    expected=(0,(a,)*4,(b,)*3,0)
    scores=[]
    for T in types(n,k,C):
        val=count(n,k,C,*T)
        if n<=10:assert brute(n,k,C,*T)==val
        scores.append((val,T))
    maxval=max(v for v,_ in scores)
    winners=[T for v,T in scores if v==maxval]
    assert expected in winners
    if C==0:assert maxval==comb(b,b//2)**3
    print(n,k,C,'valid layouts',len(scores),'max only canonical?',winners==[expected], 'M',maxval)

# For zero offset, exhaust orientation-normalized multisets and literal outputs
# on small lengths. The min-separation filter is independent of all cap proofs.
for n in range(3,11):
    for k in range((n+1)//2,(2*n)//3+1):
        r0=(3*k-n)//2
        found=0; profiles=0
        for cs in comps(n,8):
            z,a,b=cs[0],cs[1:5],cs[5:]
            # Cardinality upper follows directly from minimum column cost.
            if sum(a)+2*sum(b)>4*r0:continue
            refs={(0,1):0,(2,3):0,(0,2):1,(1,3):1,(0,3):2,(1,2):2}
            if min(a[i]+a[j]+sum(b)-b[refs[(i,j)]] for i,j in pairs)<k:continue
            profiles+=1
            found=max(found,brute(n,k,0,z,a,b,0))
        expected=0 if n%2 or k%2 else comb(2*k-n,(2*k-n)//2)**3
        assert found==expected,(n,k,found,expected)
        print('parity n',n,'k',k,'profiles passing sum bound',profiles,'max',found)
