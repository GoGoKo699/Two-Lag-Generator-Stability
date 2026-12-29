"""Arithmetic tests for both uses of the convergents."""
from math import pi, sin, sqrt
phi=(1+sqrt(5))/2
for B in (16,64,250,1024):
    a,b=1,2
    while a<8*B:
        a,b=b,a+b
    q,p=a,b
    s=0
    while a or b:
        if a and (s<=0 or b==0):
            a-=1
            s+=phi
        else:
            b-=1
            s-=1
        assert -1.000001<=s<=phi+.000001
    assert abs(s-(q*phi-p))<1e-9 and abs(s)*B<=.125
    q,p=1,2
    while 2*pi*p<=B:
        q,p=p,q+p
    for e in (1e-8,1/B,.9):
        gap=min(1,e*q/pi)
        assert 2*abs(sin(pi*q*phi))*gap<=2*e+1e-12
        assert 2*pi*q*gap>=.005*min(B,B*B*e)
    print("budget",B,"short time",s,"witness index",q)
