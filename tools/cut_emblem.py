"""Cut the traced emblem into its own elements (petals, leaves, stems, needle) for the breeze.

    python3 tools/cut_emblem.py      (needs opencv-python and numpy)

Reads  src/lib/logo.js
Writes src/lib/emblem-parts.js

All coordinates are in emblem units: the square logo is 142 x 142.
"""
import json, os, re
import cv2, numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
K=16; N=142*K
js=open('src/lib/logo.js').read(); emblem=json.loads(js[js.index('{'):js.rindex(';')])['emblem']
O=np.zeros((N,N),np.uint8)  # 1 = cream, 0 = red
cv2.fillPoly(O,[np.array([[int(round(float(v)*K*256-128)) for v in q.split()] for q in l.split('L')]) for l in re.findall('M([^Z]*)Z',emblem['d'])],1,cv2.LINE_8,8)
def poly(p): m=np.zeros((N,N),np.uint8); cv2.fillPoly(m,[np.array([[int(x*K),int(y*K)] for x,y in p])],1); return m
def disc(x,y,r): m=np.zeros((N,N),np.uint8); cv2.circle(m,(int(x*K),int(y*K)),int(r*K),1,-1); return m
def stroke(p,w): m=np.zeros((N,N),np.uint8); cv2.polylines(m,[np.array([[int(x*K),int(y*K)] for x,y in p])],False,1,int(w*K)); return m
# carved lines and flower eyes = red areas fully enclosed by cream (not the big window openings)
n,lab,st,cen=cv2.connectedComponentsWithStats(1-O,connectivity=4)[:4]
openings=[lab[int(y*K),int(x*K)] for x,y in [(0.5,0.5),(50,100),(50,65),(95,50),(132,60),(131,118),(111,133),(38,76)] ]
slit=np.zeros((N,N),np.uint8)
for i in range(1,n):
    if i not in openings and st[i,4]>25: slit[lab==i]=1
S=O|slit      # solid silhouette
keep38=lab==lab[int(76*K),int(38*K)]; slit[keep38]=1; S[keep38]=1
hub1,hub2=(14,16),(113.5,108.5)
P=[(6.5,8),(68,8.2),(108,8.6),(112,10),(116,11.7),(120,14.5),(124,18.2),(127,22),(129.4,26),(131.3,30),(132.5,34),(133.6,38),(133.7,85),(134.2,88),(134.2,113),(133.6,114),(133.6,124),(134.2,126),(134.2,134.8),(26.8,134.8),(22.5,132.9),(18,130),(14.5,126),(11,120),(9.5,116),(8,111),(7.2,108),(7.2,76),(6.5,73.5)]
vine=[(4,68),(9,73.5),(13,78),(18,81),(24,83),(29.5,83.7),(34,83.5),(40,82),(46,79.7),(52,76.5),(57,73),(61,68.5),(65,62),(67.5,56),(69.5,48),(71,41),(72.3,35),(74,29),(76,23),(80,17.5),(86,14.2),(94,13.3),(101,15),(106.5,20),(109,27),(109.2,32)]
sprig=[(90,134.5),(84,133),(79,130.5),(74,127.5),(69,124),(64,120.5),(60,117.5),(56,116),(51,115.5),(47,116.3)]
T=[ # name, kind, pivot, region
 ('frame','fixed',None,(1-poly(P))|poly([(6,54),(8.2,62),(8.9,67.6),(9.6,69),(9,71),(8,74),(6,74)])),
 ('f1hub','fixed',hub1,disc(14,16,31)),
 ('f1a','petal',hub1,poly([(10,3),(52,3),(61,4.6),(66.8,7.6),(69.2,10.2),(72,14),(72,30),(43.6,28.6),(14,18)])),
 ('f1b','petal',hub1,poly([(14,14),(43.6,28.3),(50,29),(56,36),(58.5,42),(60,58),(36,58),(26.3,49.4),(12,16)])),
 ('f1c','petal',hub1,poly([(3,12),(16,14),(26.4,49.2),(31,50),(31,80),(19,79.5),(15,77),(11.5,72.5),(9.6,69),(8.9,67.6),(5,60),(3,50)])),
 ('f2hub','fixed',hub2,disc(113.5,108.5,13.6)),
 ('f2up','petal',hub2,poly([(113.5,110),(109.5,94.5),(109,93),(109,57),(133,57),(133,80),(127.1,89.2)])),
 ('f2r','petal',hub2,poly([(112,108),(127.1,89.1),(134.5,85.5),(137,87),(137,112),(133.8,113.2),(126.3,115.3)])),
 ('f2lr','petal',hub2,poly([(112,107),(126.3,115.2),(134.3,124.5),(137,126),(137,138),(116,138),(115.8,134),(113.3,124.2)])),
 ('f2ll','petal',hub2,poly([(114,107),(113.3,124.3),(110,130),(104.1,134.6),(104,138),(90,138),(90.2,130),(93,122),(99.2,117.4)])),
 ('f2l','petal',hub2,poly([(115,108),(99.3,117.6),(92,121.5),(75,122),(75,103),(101.5,103.3)])),
 ('f2ul','petal',hub2,poly([(114,110),(101.6,103.4),(96,101),(74,85),(74,68),(95,68),(104,75),(108,84),(109.6,94)])),
 ('vine','stem',None,stroke(vine,4.4)&(1-poly([(3,12),(31,12),(31,79.6),(19,79.5),(15,77),(11.5,72.5),(9.6,69),(8.9,67.6),(3,67)]))),
 ('sprig','stem',None,stroke(sprig,3.0)),
 ('v1','leaf',(38,82),poly([(33.8,83),(33.8,68),(42,68),(42,80),(39.5,83)])),
 ('v2','leaf',(64.3,64.5),poly([(66,61.5),(71,62),(71,87),(59.9,87),(59.9,72),(62,67)])),
 ('v3','leaf',(70,43),poly([(56,30),(62,30),(67,32.5),(69.3,37),(70.4,40.6),(71,45),(69,46),(60,42.5)])),
 ('v4','leaf',(75,28),poly([(74.5,25.6),(80,22.5),(94,22.5),(94,31),(75,30.6)])),
 ('v5','leaf',(109,31),poly([(106.5,29.5),(111.5,29.5),(112,45),(100,58),(91,59),(90,45),(101,31)])),
 ('needle','needle',(31.6,83),disc(31.5,80.8,1.2)|poly([(30.5,85.4),(34.2,85.4),(36,105),(33,105)])),
 ('s1','leaf',(63.5,120),poly([(58.6,102),(68,102),(68,116),(65.6,121),(62.5,120),(60.2,117),(58.6,115)])),
 ('s2','leaf',(69.8,125),poly([(67.8,123.6),(71,125.4),(72.2,127),(69,130.5),(62.5,130.5),(63,127)])),
 ('s3','leaf',(48.5,116.2),poly([(48.5,114),(49.5,117),(49,118.5),(47,122.5),(42,127),(33,127),(30,127),(31,113)])),
]
def path(m,minA):
    u=cv2.GaussianBlur(cv2.copyMakeBorder(m*255,4,4,4,4,cv2.BORDER_CONSTANT,value=0),(0,0),2.6); b=(u>127).astype(np.uint8)
    d=''
    for c in cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[-2]:
        if cv2.contourArea(c)<minA: continue
        a=cv2.approxPolyDP(c,0.7,True).reshape(-1,2)
        if len(a)>2: d+='M'+'L'.join('%g %g'%(round((q[0]-4+.5)/float(K),2),round((q[1]-4+.5)/float(K),2)) for q in a)+'Z'
    return d
out=[]; U=np.zeros((N,N),np.uint8); CU=np.zeros((N,N),np.uint8); owned=np.zeros((N,N),np.uint8)
for name,kind,piv,r in T:
    m=S&r; U|=m
    cut=slit&r if kind in('petal','leaf') or name in('f1hub','f2hub') else slit*0
    if name=='f1hub': cut=slit&disc(14,16,9)
    if name=='f2hub': cut=slit&disc(113.5,108.5,6.5)
    if kind=='petal': # whole carved line goes with the petal holding most of it
        cut=np.zeros((N,N),np.uint8)
        for i in range(1,n):
            if st[i,4]>25 and i not in openings and cv2.countNonZero(((lab==i)&(r>0)).astype(np.uint8))>.6*st[i,4] and not (disc(14,16,9)|disc(113.5,108.5,6.5))[int(cen[i][1]),int(cen[i][0])]: cut[lab==i]=1
    CU|=cut
    o={'name':name,'kind':kind,'d':path(m,30),'cut':path(cut,12)}
    if piv: o['pivot']=list(piv)
    if kind=='petal':
        ys,xs=np.nonzero(m); o['dir']=round(float(np.degrees(np.arctan2(ys.mean()/K-piv[1],xs.mean()/K-piv[0]))),1)
    if name in('vine','sprig'): o['line']=[list(q) for q in (vine if name=='vine' else sprig)]
    out.append(o)
R=U&(1-CU); D=(R!=O)
print('parts',len(out),'mismatch px %.3f%%'%(100.*D.sum()/O.sum()))
ys,xs=np.nonzero(cv2.erode(D.astype(np.uint8),np.ones((5,5),np.uint8))); 
if len(xs): print('where',sorted(set(zip((xs//K//4*4).tolist(),(ys//K//4*4).tolist()))))
open('src/lib/emblem-parts.js','w').write('// The Chithram emblem cut into its own elements (made by tools/cut_emblem.py)\nwindow.EMBLEM_PARTS='+json.dumps(out)+';\n')
