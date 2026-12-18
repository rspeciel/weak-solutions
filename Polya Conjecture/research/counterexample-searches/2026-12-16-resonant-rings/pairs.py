"""Exact two-ring interaction estimates. Run beside cover.py with assertions enabled."""
import cover as c

def check_pair(s,r,t,a,expected):
    assert 0<r<t and s>=4 and s%2==0
    # Units are thousandths of a length. Relative stagger is pi/s.
    c.S=s
    c.sine=c.cospi(s//2-1,s)
    c.weights=[1 if p==0 or 2*p==s else 2 for p in range(s//2+1)]
    assert (t-r)**2*c.P + 2*t*r*(c.P-c.cospi(1,s)[1]) > 4*a*a*c.P
    core=c.disk(c.num(r-a,1000),c.L)[0]
    k=c.local(c.num(a,1000))[0]
    l,h=(c.check(u,a,c.orbit(c.num(u,1000))) for u in (r,t))
    assert (core,k,l,h) == expected
    separate=l+h
    joint_max=c.NR-core
    joint_min=max(l,h)+s*k
    strict=78000**2-2*s*a*a-4000000*(c.NR-joint_min)
    assert strict>0 and separate>joint_max>=joint_min
    print('PASS',s,expected,'joint',joint_min,joint_max,
          'interaction >=',separate-joint_max,'deficit >=',strict,'/ 4000000')

if __name__=='__main__':
    check_pair(56,65458,71692,3660,(923,1,288,286))
    check_pair(66,68988,74600,3281,(1049,1,294,235))
    check_pair(138,73570,76400,1598,(1261,0,224,121))
