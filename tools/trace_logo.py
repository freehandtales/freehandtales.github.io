"""Trace the Chithram logo picture into vector shapes.

    python3 tools/trace_logo.py      (needs opencv-python and numpy)

Reads  brand/logo-source.png
Writes src/lib/logo.js, brand/emblem.svg, brand/wordmark.svg

The crop boxes at the bottom fit the current 340 x 443 px source. For a new logo
file, update them, then run tools/cut_emblem.py as well.
"""
import json, os
import cv2, numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
im=cv2.imread('brand/logo-source.png').astype(np.float32)
g=im[:,:,1]  # green: red bg ~3, blush ~205
K=8
def trace(x0,y0,x1,y1,minA):
    c=g[y0:y1,x0:x1]
    u=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC)
    u=cv2.GaussianBlur(u,(0,0),1.7)
    b=(u>132).astype(np.uint8)
    b=cv2.copyMakeBorder(b,2,2,2,2,cv2.BORDER_CONSTANT,value=0)
    r=cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    cs=r[-2]; d=[]; n=0
    for p in cs:
        if abs(cv2.contourArea(p))<minA: continue
        a=cv2.approxPolyDP(p,1.0,True).reshape(-1,2)
        if len(a)<3: continue
        n+=len(a)
        d.append('M'+'L'.join('%g %g'%(round((q[0]-2)/float(K),2),round((q[1]-2)/float(K),2)) for q in a)+'Z')
    print(len(d),n); return {'w':x1-x0,'h':y1-y0,'d':''.join(d)}
out={'emblem':trace(104,90,246,232,7),'wordmark':trace(5,258,337,334,7)}
open('src/lib/logo.js','w').write('// Vector trace of the Chithram logo\nwindow.CHITHRAM='+json.dumps(out)+';\n')
for k,v in out.items():
    open('brand/%s.svg'%k,'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d"><path fill="#F2CFC5" fill-rule="evenodd" d="%s"/></svg>'%(v['w'],v['h'],v['d']))
