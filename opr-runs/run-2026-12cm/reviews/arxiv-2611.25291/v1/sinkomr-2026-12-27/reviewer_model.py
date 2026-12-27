"""Reviewer's independent mean-field rebuild of the XXZ+D model (Table II of arXiv:2611.25291v1). Needs numpy."""
import numpy as np
muB=0.0578838; kB=0.0861733  # meV/T, meV/K
Jx=1.06; Jz=1.22*Jx; G=np.diag([1.09,1.09,0.77])
def Jmat(D,Lam=0.0):
    return np.array([[Jx,0,Lam-D],[0,Jx,0],[Lam+D,0,Jz]])

def solve(B,T,D=0.05,starts=None,tol=1e-11,itmax=200000):
    """Mean-field moments <S1>,<S2> (S=1/2), lowest free energy per pair over several starts."""
    J=Jmat(D); h0=muB*(G@B)
    if starts is None:
        starts=[((1,0,1),(1,0,-1)),((0,0,-1),(0,0,1)),((0,0,1),(0,0,-1)),((-1,0,1),(-1,0,-1)),((1,.3,.2),(-1,.3,.2)),((0,1,.2),(0,-1,.2))]
    m=np.array([[np.array(a,float)/np.linalg.norm(a)*0.5 for a in s] for s in starts])
    m1,m2=m[:,0],m[:,1]
    mix=0.6
    for it in range(itmax):
        def upd(h):
            n=np.linalg.norm(h,axis=1,keepdims=True)
            amp=0.5 if T==0 else 0.5*np.tanh(n/(2*kB*T))
            return amp*h/np.maximum(n,1e-300)
        a=upd(h0-3*m2@J.T); d1=np.abs(a-m1).max(); m1=m1+mix*(a-m1)
        b=upd(h0-3*m1@J);   d2=np.abs(b-m2).max(); m2=m2+mix*(b-m2)
        if max(d1,d2)<tol: break
    E=3*np.einsum('ni,ij,nj->n',m1,J,m2)-(m1+m2)@h0
    if T==0: F=E
    else:
        n1=np.linalg.norm(h0-3*m2@J.T,axis=1); n2=np.linalg.norm(h0-3*m1@J,axis=1)
        F=-3*np.einsum('ni,ij,nj->n',m1,J,m2)-kB*T*(np.log(2*np.cosh(n1/(2*kB*T)))+np.log(2*np.cosh(n2/(2*kB*T))))
    i=int(np.argmin(F))
    return m1[i],m2[i],F[i]

def field(plane,th,B):
    """th in degrees. ac: a at 90, c* at 180. ab: a at 90, b at 180. bc: b at 90, c* at 180."""
    t=np.radians(th-90); s=np.sin(t); c=np.cos(t)
    x,y,z=np.eye(3)
    e1,e2={'ac':(x,z),'ab':(x,y),'bc':(y,z)}[plane]
    return B*(c*e1+s*e2), B*(-s*e1+c*e2)

def torque(plane,th,B,T,D=0.05,**kw):
    Bv,dB=field(plane,th,B)
    m1,m2,_=solve(Bv,T,D,**kw)
    return muB*((m1+m2)@G@dB)/2   # meV/rad/site, = -dF/dtheta


# ---------------------------------------------------------------------------
# Reviewer checks. Usage: python3 reviewer_model.py {torque|finiteT|spinflop|metastable|gstagger|gfinite}
# Some sections take several minutes.
# ---------------------------------------------------------------------------
def torques(T, D=0.05, B=4.0):
    th = np.arange(0.5, 360, 3.0)
    for plane in ("ac", "ab", "bc"):
        tq = np.array([torque(plane, x, B, T, D, itmax=20000, tol=1e-9) for x in th])
        jump = (torque(plane, 180.05, B, T, D) - torque(plane, 179.95, B, T, D)) / 2
        print(f"T={T:.2f} K D={D} {plane}: peak {tq.max()*1e3:.3f}, p2p {np.ptp(tq)*1e3:.3f}, "
              f"half-jump at 180 {jump*1e3:.3f}  (1e-3 meV/rad/site)")

def solve_g(B, g1, g2):
    """T=0, D=0, site-dependent g tensors."""
    J = Jmat(0.0); h1 = muB*(g1.T@B); h2 = muB*(g2.T@B); best = None
    for s in [((1,0,1),(1,0,-1)), ((0,0,-1),(0,0,1)), ((0,0,1),(0,0,-1)), ((-1,0,1),(-1,0,-1))]:
        m1, m2 = [0.5*np.array(v, float)/np.linalg.norm(v) for v in s]
        for _ in range(60000):
            a = h1 - 3*J@m2; n1 = m1 + 0.6*(0.5*a/np.linalg.norm(a) - m1)
            b = h2 - 3*J.T@n1; n2 = m2 + 0.6*(0.5*b/np.linalg.norm(b) - m2)
            d = max(np.abs(n1-m1).max(), np.abs(n2-m2).max()); m1, m2 = n1, n2
            if d < 1e-10:
                break
        E = 3*m1@J@m2 - m1@h1 - m2@h2
        if best is None or E < best[0]:
            best = (E, m1, m2)
    return best[1], best[2]

TN_MF = 11.26  # K, mean-field ordering temperature of this parameter set

def _upd(h, T):
    n = np.linalg.norm(h)
    return (0.5 if T == 0 else 0.5*np.tanh(n/(2*kB*T)))*h/n

def _relax(J, h1, h2, m1, m2, T, itmax=200000):
    """Damped iteration from a given state: stays in that local minimum while it exists."""
    for _ in range(itmax):
        a = m1 + 0.6*(_upd(h1 - 3*J@m2, T) - m1); b = m2 + 0.6*(_upd(h2 - 3*J.T@a, T) - m2)
        d = max(np.abs(a-m1).max(), np.abs(b-m2).max()); m1, m2 = a, b
        if d < 1e-10:
            break
    return m1, m2

def metastable(T, psi, D=0.05, Bmax=45.0):
    Bs = np.arange(0.25, Bmax+0.01, 0.25); tq = []; mxs = []
    m = None
    for B in Bs:
        Bv, dB = field("ac", 180-psi, B); h = muB*(G@Bv)
        if m is None:
            for z in (1, -1):
                trial = _relax(Jmat(D), h, h, np.array([0, 0, .4*z]), np.array([0, 0, -.4*z]), T)
                if (trial[0]+trial[1])[0] < 0:
                    m = trial
        m = _relax(Jmat(D), h, h, *m, T)
        tq.append(muB*((m[0]+m[1])@G@dB)/2); mxs.append((m[0]+m[1])[0]/2)
    return Bs, np.array(tq), np.array(mxs)

def torque_g(plane, th, B, T, D, d):
    g1 = G.copy(); g1[0, 2] = g1[2, 0] = d
    g2 = G.copy(); g2[0, 2] = g2[2, 0] = -d
    Bv, dB = field(plane, th, B); h1 = muB*(g1.T@Bv); h2 = muB*(g2.T@Bv); J = Jmat(D); best = None
    for s in [((1,0,1),(1,0,-1)), ((0,0,-1),(0,0,1)), ((0,0,1),(0,0,-1)), ((-1,0,1),(-1,0,-1))]:
        start = [0.5*np.array(v, float)/np.linalg.norm(v) for v in s]
        m1, m2 = _relax(J, h1, h2, *start, T, itmax=20000)
        a = h1 - 3*J@m2; b = h2 - 3*J.T@m1
        if T == 0:
            F = 3*m1@J@m2 - m1@h1 - m2@h2
        else:
            F = -3*m1@J@m2 - kB*T*sum(np.log(2*np.cosh(np.linalg.norm(h)/(2*kB*T))) for h in (a, b))
        if best is None or F < best[0] - 1e-12:
            best = (F, m1, m2)
    return muB*(best[1]@g1.T@dB + best[2]@g2.T@dB)/2

if __name__ == "__main__":
    import sys
    what = sys.argv[1] if len(sys.argv) > 1 else "torque"
    if what == "torque":
        torques(0)
    elif what == "finiteT":
        for D in (0.05, 0.08, 0.10, 0.11, 0.13):
            torques(0.978*TN_MF, D)
    elif what == "spinflop":
        for D in (0.05, 0.11):
            for t in (0, 0.66, 0.81, 0.91):
                def mx(B):
                    m1, m2, _ = solve(np.array([0, 0, B]), t*TN_MF, D, itmax=100000, tol=1e-10)
                    return abs(m1[0]+m2[0])/2
                on = [B for B in range(4, 81, 4) if mx(B) > 1e-3]
                lo, hi = max(on), max(on)+4
                for _ in range(8):
                    mid = (lo+hi)/2
                    lo, hi = (mid, hi) if mx(mid) > 1e-3 else (lo, mid)
                print(f"D={D} t={t}: H||c* transition near {lo:.1f} T", flush=True)
        # tilted field: derivative of the equilibrium curve, both extrema
        Bs = np.arange(1, 45.01, 0.25)
        for t in (0.66, 0.81, 0.91):
            for psi in (0.2, 1, 3, 5):
                tq = np.array([torque("ac", 180-psi, B, t*TN_MF, itmax=40000, tol=1e-9) for B in Bs])
                d = np.gradient(tq, Bs); i, j = int(np.argmax(d)), int(np.argmin(d))
                print(f"t={t} tilt={psi}: dtau/dH max at {Bs[i]:.2f} T, min at {Bs[j]:.2f} T; "
                      f"torque changes sign: {bool((np.sign(tq) != np.sign(tq[0])).any())}", flush=True)
        for angle in (0, 20, 45, 70):  # boundary in the bc* plane, T=0
            r = np.radians(angle); u = np.array([0, np.sin(r), np.cos(r)])
            lo, hi = 5.0, 90.0
            for _ in range(12):
                mid = (lo+hi)/2
                m1, m2, _ = solve(mid*u, 0, 0.05, itmax=400000, tol=1e-11)
                lo, hi = (mid, hi) if abs(m1[0]+m2[0])/2 > 2e-3 else (lo, mid)
            print(f"bc* {angle} deg from c*: spontaneous mx vanishes near {lo:.1f} T")
    elif what == "metastable":
        # follow, with increasing field, the domain whose moment opposes the field component along a
        for t in (0.27, 0.66, 0.81, 0.91):
            for psi in (0.2, 1, 3, 5):
                Bs, tq, mxs = metastable(t*TN_MF, psi)
                i = int(np.argmax(np.abs(np.diff(mxs))))
                sign = np.where(np.sign(tq[1:]) != np.sign(tq[:-1]))[0]
                print(f"t={t} tilt={psi}: largest step in mx at {Bs[i+1]:.2f} T; "
                      f"torque changes sign at {[float(Bs[k+1]) for k in sign]}", flush=True)
    elif what == "gfinite":
        # DM (D=0.05, equal g) against staggered g_xz (D=0): full angular curves, T=0 and data temperature
        for T in (0, 0.978*TN_MF):
            for B in (1, 4):
                for plane in ("ac", "ab", "bc"):
                    th = np.arange(0.5, 360, 3.0)
                    a = np.array([torque_g(plane, x, B, T, 0.05, 0.0) for x in th])
                    c = np.array([torque_g(plane, x, B, T, 0.0, 0.023) for x in th])
                    print(f"T={T:.2f} B={B} {plane}: peak DM {a.max()*1e3:.3f}, g {c.max()*1e3:.3f}, "
                          f"max difference/peak {np.abs(a-c).max()/np.abs(a).max():.3f}", flush=True)
    elif what == "gstagger":
        d = 0.023
        g1 = G.copy(); g1[0,2] = g1[2,0] = d
        g2 = G.copy(); g2[0,2] = g2[2,0] = -d
        def tq(plane, th, B=4.0):
            Bv, dB = field(plane, th, B); m1, m2 = solve_g(Bv, g1, g2)
            return muB*(m1@g1.T@dB + m2@g2.T@dB)/2
        for plane in ("ac", "ab", "bc"):
            v = [tq(plane, x) for x in np.arange(0.5, 360, 3)]
            print(plane, f"4 T peak {max(v)*1e3:.3f}, half-jump at 180 {(tq(plane,180.05)-tq(plane,179.95))/2*1e3:.3f}")
