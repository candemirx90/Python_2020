# smooth the raised lettering on the tyre side: every ring keeps its own typical shade
import cv2,numpy as np
for n,e in((7,'jpg'),(8,'png'),(9,'png')):
    a=cv2.imread(f'imgm/img{n}.{e}',-1);s=a.shape[0]/1024;h,w=a.shape[:2];y,x=np.mgrid[:h,:w];r=np.hypot(x-425*s,y-600*s);R=np.round(r).astype(int);o=a.copy()
    q=(r>279*s)&(r<404*s)&(x<850*s)
    for k in np.unique(R[q]):
        m=q&(R==k);o[m]=np.median(a[m],axis=0) if a.ndim>2 else np.median(a[m])
    cv2.imwrite(f'imgm/new{n}.png',o)
cv2.imwrite('imgm/t.jpg',np.hstack([cv2.resize(cv2.convertScaleAbs(cv2.imread(f'imgm/new{n}.png'),alpha=2.5),(500,500)) for n in(7,8,9)]))
