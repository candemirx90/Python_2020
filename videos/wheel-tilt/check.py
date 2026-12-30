"""Geometry check: the wheel touches the ground, tilts the right way, and the axis never moves."""
import numpy as np, motion as m
for f in range(0,m.N,3):
    s=float(m.steer(f/m.FPS)); m.at(f/m.FPS)
    for k in 'RL':
        M,c,dz,cb=m.corner(k,s); assert np.allclose(M@m.AX,m.AX)
        inner=(s>0)==(k=='R')
        if abs(s)>.02: assert (cb>0)==inner,(f,k,cb)
        a=np.linspace(0,2*np.pi,4000); P=np.array([[x,r*np.cos(q),r*np.sin(q)] for x,r in((.0905,.3148),(-.0905,.3148),(.098,.31),(-.098,.31),(0,.32)) for q in a[::8]])
        z=(P@M.T+c)[:,2].min(); assert -.012<z<.002,(f,k,z)
print('ok',m.N,'frames')
