import film as F,drive,json,plan as P
from math import ceil
m=drive.m; use={}
real=F.clipf
class R:
    def __init__(s): s.i=set()
for n in range(ceil(P.e['OUT']*30)):
    t=n/30; k=[a for a,b in zip(F.ORDER,F.ST) if b<=t+1e-9][-1]; use.setdefault(k,set())
    if k in('cart','flip','speed','price','too','unwind','table'): continue
    F.clipf=lambda i,k=k:(use[k].add(min(608,max(0,i))),real(i))[1]
    try: F.base(k,t)
    finally: F.clipf=real
al=set().union(*use.values())|set(range(362,366))|set(range(604,608))      # the last eight: scenes running on while they blend into the next
A=sorted(i for i in al if i/30<5.5); G=sorted(i for i in al if i/30>=5.5)
src=lambda i:m.source(i)
dr=drive.frames(); st=sorted({drive.idx(f/30) for f in dr})
W=sorted({i for i in A}|set(st)); U=sorted({src(i) for i in G})
json.dump(dict(A=A,G=G,src={i:src(i) for i in G},drive=dr),open('jobs.json','w'))
J=['N90','O90']+[f'S{i}' for i in st]+[f'W{i}' for i in W]+[f'{k}{i}' for i in U for k in'ABE']; print(len(J),'small',len(dr),'driving; clip frames',len(A),'solid',len(G),'see-through',len(U),'unique'); print({k:(min(v),max(v)) for k,v in use.items() if v})
FAR=sorted({src(i) for i in G if drive.m.ghost(i/30)>.02 and i<366 and drive.farbox(src(i)/30)}); J+=[f'{k}{i}' for i in FAR for k in'abe']; print(len(FAR),'with far spring')
open('small.txt','w').write(' '.join(J)); open('big.txt','w').write(' '.join(f'm{f}' for f in dr))
