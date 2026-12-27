# Run from the folder that holds reel.py. Writes path.json (van path, contact index, bollard position).
import json,sys
sys.argv=['x','none']
import reel as r
f=lambda P:[[round(float(v),4) for v in p] for p in P[::4]]
json.dump(dict(P1=f(r.P1),P2=f(r.P2),ic=r.ic//4,bol=[float(v) for v in r.BOL]),open('path.json','w'))
