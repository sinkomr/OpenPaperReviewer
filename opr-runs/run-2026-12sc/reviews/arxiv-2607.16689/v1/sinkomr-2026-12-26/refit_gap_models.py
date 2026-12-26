# Refit used in claims C-02, C-06 to C-08. Needs numpy, scipy and pdftocairo -svg of pages 19 and 20 as p19.svg, p20.svg in <base>/C0443/.
# Part 1: marker extraction (save as <base>/ex.py). Part 2: fits (save as <base>/fit.py). Part 3: field correction (<base>/brandt.py).

# ===== ex.py =====
import re,sys
def paths(fn):
    s=open(fn).read()
    for m in re.finditer(r'<path ([^>]*?)/>',s):
        a=m.group(1)
        d=re.search(r'\bd="([^"]*)"',a)
        if not d: continue
        f=re.search(r'\bfill="([^"]*)"',a); st=re.search(r'\bstroke="([^"]*)"',a)
        t=re.search(r'transform="matrix\(([^)]*)\)"',a)
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',d.group(1))]
        pts=list(zip(n[0::2],n[1::2]))
        if t:
            A,B,C,D,E,F=[float(v) for v in t.group(1).split(',')]
            pts=[(A*x+C*y+E,B*x+D*y+F) for x,y in pts]
        xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
        yield dict(fill=f.group(1) if f else None, stroke=st.group(1) if st else None,
            cx=(min(xs)+max(xs))/2, cy=(min(ys)+max(ys))/2, w=max(xs)-min(xs), h=max(ys)-min(ys), n=len(pts))

# ===== fit.py =====
"""Refit the gap models to marker positions read from the vector figures of arXiv:2607.16689v1."""
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, sys.argv[1]); from ex import paths
W = sys.argv[1] + '/C0443/'

def marks(fn, colour):
    return [p for p in paths(W+fn) if p['fill'] and p['fill'].startswith('rgb('+colour)]
e19 = [p for p in marks('p19.svg', '80.999756') if p['cx'] > 369 and p['w'] > 2.7][:17]
f19 = [p for p in marks('p19.svg', '50.999451') if p['cx'] > 345][:27]
def sf(pts, y0, per):
    d = np.array([[(p['cx']-345.68)/134.1, (y0-p['cy'])/per] for p in pts]); d = d[d[:,1] > 0.05]
    return d[np.argsort(d[:,0])]
def cp(colour, y0):
    d = np.array([[(p['cx']-43.52)/151.75, (y0-p['cy'])/41.66] for p in marks('p20.svg', colour)])
    return d[np.argsort(d[:,0])]
SF = {'ScIr2': sf(e19, 123.05, 16.96), 'Si': sf(f19, 243.91, 45.57)}
CP = {'ScIr2': cp('80.999756', 119.04), 'Si': cp('71.998596', 239.6)}

def angles(kind, a=0.0):
    """Gap angular factor and normalised quadrature weights."""
    x, w = np.polynomial.legendre.leggauss(24); x = (x+1)/2; w = w/2
    if kind == 's': return np.ones(1), np.ones(1)
    if kind == 'd': return np.cos(x*np.pi/2), w
    if kind == 'p': th = x*np.pi/2; return np.sin(th), w*np.sin(th)*np.pi/2
    if kind == 'as': return (1+a*np.cos(x*np.pi)), w
gx, gw = np.polynomial.legendre.leggauss(400)
X = (gx+1)*20; XW = gw*20
def delta(t, d0):
    return d0*np.tanh(1.82*(1.018*np.clip(1/t-1, 0, None))**0.51)
def rho(t, d0, kind, a=0.0):
    g, gwt = angles(kind, a); out = []
    for ti in t:
        if ti >= 1: out.append(0); continue
        E = np.sqrt(X[None,:]**2 + (delta(ti,d0)*g[:,None])**2)
        mdf = 1/(4*ti*np.cosh(np.clip(E/(2*ti),0,300))**2)
        out.append(1 - 2*np.sum(gwt*(mdf@XW)))
    return np.array(out)
def entropy(t, d0, kind, a):
    g, gwt = angles(kind, a)
    E = np.sqrt(X[None,:]**2 + (delta(t,d0)*g[:,None])**2)
    y = np.clip(E/t, 0, 500)
    s = np.log1p(np.exp(-y)) + y/(np.exp(y)+1)
    return 6/np.pi**2*np.sum(gwt*(s@XW))
def heat(t, d0, kind, a=0.0):
    h = 2e-4
    return np.array([1.0 if ti >= 1 else (entropy(ti+h,d0,kind,a)-entropy(ti-h,d0,kind,a))/(2*h) for ti in t])

# model name -> (starting vector, lower, upper, function(params, func, t))
M = {
 's':   ([2],[0.5],[5],            lambda p,F,t: F(t,p[0],'s')),
 'p':   ([2.5],[0.5],[6],          lambda p,F,t: F(t,p[0],'p')),
 'd':   ([3],[0.5],[7],            lambda p,F,t: F(t,p[0],'d')),
 's+s': ([1.6,2.6,.6],[0.3,0.3,0],[5,6,1], lambda p,F,t: p[2]*F(t,p[0],'s')+(1-p[2])*F(t,p[1],'s')),
 's+d': ([1.9,2.6,.7],[0.3,0.3,0],[5,7,1], lambda p,F,t: p[2]*F(t,p[0],'s')+(1-p[2])*F(t,p[1],'d')),
 'aniso-s': ([2,.3],[0.5,0],[5,.95], lambda p,F,t: F(t,p[0],'as',p[1])),
}
def run(name, d, F, scale, resid=False, sig=1.0, tmax=9.0):
    p0, lo, hi, f = M[name]; p0, lo, hi = list(p0), list(lo), list(hi)
    d = d[d[:,0] < tmax]; t, y = d[:,0], d[:,1]
    if scale: p0 += [y.max()]; lo += [0]; hi += [20]
    if resid: p0 += [0.05]; lo += [0]; hi += [0.5]
    def res(p):
        if scale: m = p[-1]*f(p, F, t)
        elif resid: m = p[-1] + (1-p[-1])*f(p, F, t)
        else: m = f(p, F, t)
        return (m-y)/sig
    r = least_squares(res, p0, bounds=(lo,hi), x_scale=0.3, diff_step=1e-3)
    n, k = len(y), len(p0); sse = np.sum(r.fun**2)
    return sse, sse/(n-k), n, k, r.x

for s, d in SF.items():
    print(f'\n== superfluid density {s}: N={len(d)}, t_min={d[0,0]:.3f}; rms in um^-2')
    for name in M:
        sse, red, n, k, x = run(name, d, rho, True)
        print(f'{name:8s} k={k} SSE={sse:.5f} rms={np.sqrt(sse/n):.4f} SSE/(N-k)={red:.6f} ', np.round(x,3))
for s, d in ({} if 'sfonly' in sys.argv else CP).items():
    print(f'\n== Ce/gamma T {s}: N={len(d)}, t_min={d[0,0]:.3f}')
    print(' data', ' '.join(f'({a:.3f},{b:.3f})' for a,b in d))
    for tmax, label in ((9, 'all points'), (0.9, 't<0.9')):
        print(' --', label)
        for name in M:
            for rs in (False, True):
                sse, red, n, k, x = run(name, d, heat, False, rs, tmax=tmax)
                print(f'{name+(" +res" if rs else ""):13s} k={k} N={n} SSE={sse:.4f} SSE/(N-k)={red:.5f} ', np.round(x,3))

# ===== brandt.py =====
"""Effect of the field-dependent Brandt factor, G(b)=(1-b)(1+1.21(1-sqrt(b))^3), on the TF-30 mT results."""
import sys, numpy as np
base=sys.argv[1]; sys.argv=[sys.argv[0],base,'sfonly']
exec(open(base+'/fit.py').read().split("for s, d in SF.items():")[0])
G=lambda b:(1-b)*(1+1.21*(1-np.sqrt(b))**3)
for s,Hc2,lam in (('ScIr2',0.65,425),('Si',4.8,680)):
    b=lambda t: 0.030/(Hc2*(1-t*t)/(1+t*t))
    ratio=4.83e4*G(b(0))/(1.0724e5)
    print(s,'b0=%.4f G=%.3f  true/London prefactor=%.3f  lambda0 %d -> %.0f nm'%(b(0),G(b(0)),ratio,lam,lam*np.sqrt(ratio)))
    for t in (0.3,0.5,0.7,0.8,0.85): print('   t=%.2f b=%.3f G(t)/G(0)=%.3f'%(t,b(t),G(b(t))/G(b(0))))
    d=SF[s]; d=d[b(d[:,0])<0.5]
    c=d.copy(); c[:,1]=d[:,1]*G(b(0))/G(b(d[:,0]))
    for tm in (0.8,0.9):
        print('  corrected data, t<%.1f'%tm)
        for name in ('s','s+s','s+d'):
            for lab,dd in (('as published',d),('corrected',c)):
                sse,red,n,k,x=run(name,dd[dd[:,0]<tm],rho,True)
                print('    %-4s %-13s n=%d SSE=%.4f'%(name,lab,n,sse),np.round(x,3))

# ===== chk.py (Phase 7: weighted Cp fits, fixed small gap on lambda^-2, joint fits; <base> is /root/opr-work) =====
import sys, numpy as np
from scipy.optimize import least_squares
base='/root/opr-work'; sys.argv=[sys.argv[0],base,'sfonly']
exec(open(base+'/fit.py').read().split("for s, d in SF.items():")[0])
def fit(res,p0,lo,hi):
    best=None
    for s0 in p0:
        r=least_squares(res,np.clip(s0,lo,hi),bounds=(lo,hi),diff_step=1e-3)
        if best is None or r.cost<best.cost: best=r
    return best
mk={'s+s':lambda p,F,t: p[2]*F(t,p[0],'s')+(1-p[2])*F(t,p[1],'s'),
    's+d':lambda p,F,t: p[2]*F(t,p[0],'s')+(1-p[2])*F(t,p[1],'d')}
st={'s+s':[[1.7,2,.5],[.5,1.8,.1],[1,2,.3]],'s+d':[[1.8,1.9,.7],[1.8,2.6,.8],[2,4,.9]]}
print('--- weighted Cp fits')
for s,d in CP.items():
  for wl,sig in (('rel (sig=y)',lambda y:y),('sig=sqrt y',lambda y:np.sqrt(y))):
    for tm in (0.9,9):
      for n in ('s+s','s+d'):
        m=d[:,0]<tm;t,y=d[m,0],d[m,1]
        r=fit(lambda p:(mk[n](p,heat,t)-y)/sig(y),st[n],[.3,.3,0],[5,7,1])
        print(s,wl,tm,n,np.round(r.x,3),'chi %.4f'%(2*r.cost))
print('--- SF with small gap fixed to Cp s+s solution (amplitude, large gap free)')
for s,d in SF.items():
  t,y=d[:,0],d[:,1]; small,w={'ScIr2':(0.51,0.097),'Si':(0.37,0.097)}[s]
  r=fit(lambda p:p[1]*mk['s+s']([small,p[0],w],rho,t)-y,[[1.8,5.4],[2.5,2.1]],[.5,0],[7,20])
  print(s,'fixed small',np.round(r.x,3),'SSE %.5f'%(2*r.cost))
print('--- joint SF+Cp(t<0.9) shared gaps and weight; each set scaled by its rms')
for s in CP:
  c=CP[s][CP[s][:,0]<0.9]; f=SF[s][SF[s][:,0]<0.9]
  sc={'ScIr2':(0.067,0.062),'Si':(0.045,0.030)}[s]
  for n in ('s+s','s+d'):
    r=fit(lambda p:np.r_[(mk[n](p,heat,c[:,0])-c[:,1])/sc[1],(p[3]*mk[n](p,rho,f[:,0])-f[:,1])/sc[0]],
          [x+[f[:,1].max()] for x in st[n]],[.3,.3,0,0],[5,7,1,20])
    cp_sse=np.sum((mk[n](r.x,heat,c[:,0])-c[:,1])**2); sf_sse=np.sum((r.x[3]*mk[n](r.x,rho,f[:,0])-f[:,1])**2)
    print(s,n,np.round(r.x,3),'CpSSE %.4f SFSSE %.4f total %.2f'%(cp_sse,sf_sse,2*r.cost))

# ===== joint.py (Phase 7: Cp solutions on lambda^-2 and joint fits with bounds; <base> is /root/opr-work) =====
exec(open('/root/opr-work/C0443/p7/chk.py').read().split("print('--- weighted")[0])
for s,d in SF.items():
  t,y=d[:,0],d[:,1]
  for n,p in {'ScIr2':{'s+s':[.512,1.797,.097],'s+d':[1.825,1.905,.742]},'Si':{'s+s':[.367,1.669,.097],'s+d':[1.724,1.824,.684]}}[s].items():
    m=mk[n](p,rho,t); a=np.dot(m,y)/np.dot(m,m); print(s,n,'all Cp params fixed, amplitude only: SF SSE %.4f'%np.sum((a*m-y)**2))
for s in CP:
  c=CP[s][CP[s][:,0]<0.9]; f=SF[s][SF[s][:,0]<0.9]
  sc={'ScIr2':(0.067,0.062),'Si':(0.045,0.030)}[s]
  for label,w in (('Cp rel-scale',lambda y:(0.067,0.062)),):
    for n,lo in (('s+s',.05),('s+s',.6),('s+d',.3)):
      r=fit(lambda p:np.r_[(mk[n](p,heat,c[:,0])-c[:,1])/sc[1],(p[3]*mk[n](p,rho,f[:,0])-f[:,1])/sc[0]],
          [x+[f[:,1].max()] for x in st[n]],[lo,.3,0,0],[5,7,1,20])
      cp_sse=np.sum((mk[n](r.x,heat,c[:,0])-c[:,1])**2); sf_sse=np.sum((r.x[3]*mk[n](r.x,rho,f[:,0])-f[:,1])**2)
      print(s,n,'lo',lo,np.round(r.x,3),'CpSSE %.4f SFSSE %.4f total %.2f'%(cp_sse,sf_sse,2*r.cost))

# ===== own.py (Phase 7: residuals of the paper's own plotted Cp curves; <base> is /root/opr-work) =====
import re,sys,numpy as np
sys.path.insert(0,'/root/opr-work'); from ex import paths
base='/root/opr-work'; sys.argv=[sys.argv[0],base,'sfonly']
exec(open(base+'/fit.py').read().split("for s, d in SF.items():")[0])
s=open(base+'/C0443/p20.svg').read()
cols={'s':'0%, 0%, 0%','p':'100%, 0%, 0%','d':'0%, 0%, 100%','s+s':'0%, 100%, 100%','s+p':'0%, 100%, 0%','s+d':'100%, 0%, 100%'}
curves={k:[] for k in cols}
for m in re.finditer(r'<path ([^>]*?)/>',s):
    a=m.group(1); st=re.search(r'\bstroke="rgb\(([^)]*)\)"',a); d=re.search(r'\bd="([^"]*)"',a); t=re.search(r'transform="matrix\(([^)]*)\)"',a)
    if not (st and d and t): continue
    for k,c in cols.items():
        if st.group(1)==c:
            n=[float(v) for v in re.findall(r'-?\d+\.?\d*',d.group(1))]
            A,B,C,D,E,F=map(float,t.group(1).split(','))
            pts=[(A*x+C*y+E,B*x+D*y+F) for x,y in zip(n[0::2],n[1::2])]
            if k in('s','p','d') and len(pts)<60: continue
            curves[k]+=pts
for name,y0,lo,hi in (('ScIr2',119.04,0,121),('Si',239.6,121,245)):
    d=CP[name]
    for k in cols:
        P=np.array([((x-43.52)/151.75,(y0-y)/41.66) for x,y in curves[k] if lo<y<=hi])
        P=P[(P[:,0]>0.0)&(P[:,0]<0.985)&(P[:,1]>-0.05)]
        P=P[np.argsort(P[:,0])]
        for tm in (0.9,0.31):
            m=d[:,0]<tm; yc=np.interp(d[m,0],P[:,0],P[:,1]); r=yc-d[m,1]
            if tm==0.9: a=np.sum(r*r); ra=np.sum((r/d[m,1])**2)
            else: b=np.sum(r*r)
        print(name,k,'npts',len(P),'SSE<0.9 %.4f  SSE<0.31 %.5f  relSSE<0.9 %.4f'%(a,b,ra),' curve@0.2,0.5,0.8:',np.round(np.interp([0.2,0.5,0.8],P[:,0],P[:,1]),3))
