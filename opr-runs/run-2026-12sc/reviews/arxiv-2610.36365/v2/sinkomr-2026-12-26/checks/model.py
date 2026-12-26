"""Independent re-implementation of the paper's crosstalk model (Eqs. 5-20, B2-B25)."""
import numpy as np

CAP = dict(Cq1=36.9e3, Cq2=36.5e3, Cqc=129.0e3, C1c=7.70e3, C2c=7.52e3, C12=0.99e3,
           C1ug=108e3, C1dg=100e3, C2ug=102e3, C2dg=106e3)  # aF, Table III extracted
EJ1, EJ2 = 14.473, 13.944
E11, E22, Ecc, E1c, E2c, E12 = 0.214, 0.214, 0.135, 0.0053, 0.0055, -0.00033  # GHz, Table II

def drive_eff(line):
    """line = (C1u, C1d, C2u, C2d, Cdc) in aF -> effective differential drive vector (Eq. B25)."""
    a, b, c, d, e = line
    k = CAP
    C = np.array([
        [k["Cq1"]+k["C1ug"]+k["C1c"]+k["C12"]+a, -k["Cq1"], 0, -k["C12"], -k["C1c"]],
        [-k["Cq1"], k["Cq1"]+k["C1dg"]+b, 0, 0, 0],
        [0, 0, k["Cq2"]+k["C2c"]+k["C2ug"]+c, -k["Cq2"], -k["C2c"]],
        [-k["C12"], 0, -k["Cq2"], k["Cq2"]+k["C2dg"]+k["C12"]+d, 0],
        [-k["C1c"], 0, -k["C2c"], 0, k["Cqc"]+k["C1c"]+k["C2c"]+e]], float)
    S = np.array([[1,1,0,0,0],[0,0,1,1,0],[1,-1,0,0,0],[0,0,1,-1,0],[0,0,0,0,1]], float)
    Si = np.linalg.inv(S)
    Cn = Si.T @ C @ Si
    q = Si.T @ np.array(line, float)
    return q[2:] - Cn[2:, :2] @ np.linalg.solve(Cn[:2, :2], q[:2])

def rabi(line, EJc, victim_or_target):
    """Drive amplitude (arbitrary units) on dressed qubit 0 or 1, at its own resonance."""
    j = victim_or_target
    ct = drive_eff(line)
    Ec = np.array([[E11, E12, E1c], [E12, E22, E2c], [E1c, E2c, Ecc]])
    EJ = np.array([EJ1, EJ2, EJc])
    eps = (Ec @ ct) * (8 * EJ / np.diag(Ec))**0.25
    w = np.sqrt(8*np.diag(Ec)*EJ) - np.diag(Ec)
    g = lambda i, m: -Ec[i, m] * (4*EJ[i]*EJ[m] / (Ec[i, i]*Ec[m, m]))**0.25
    g12, g1c, g2c = g(0, 1), g(0, 2), g(1, 2)
    Om = w[j]
    for _ in range(100):
        h = 2*Om
        wt = w - np.array([g12**2+g1c**2, g12**2+g2c**2, g1c**2+g2c**2]) / h
        t12, t1c, t2c = g12+g1c*g2c/h, g1c+g12*g2c/h, g2c+g12*g1c/h
        lt = eps + np.array([g12*eps[1]+g1c*eps[2], g12*eps[0]+g2c*eps[2], g1c*eps[0]+g2c*eps[1]]) / h
        M = np.array([[wt[0], -t12, -t1c], [-t12, wt[1], -t2c], [-t1c, -t2c, wt[2]]])
        val, vec = np.linalg.eigh(M)
        m = np.argmax(np.abs(vec[j]))
        new = val[m]
        if abs(new-Om) < 1e-10:
            break
        Om = new
    wc_bare = w[2]
    return vec[:, m] @ lt * np.sign(vec[j, m]), wc_bare

def EJc_of_wc(wc):
    return (wc + Ecc)**2 / (8*Ecc)

def curves(line, target, wcs, k=1.0, ref=1.0):
    """(self, cross) Rabi in MHz; self calibrated to 20 MHz at wc = ref GHz."""
    norm = 20.0 / abs(rabi(line, EJc_of_wc(ref), target)[0])
    s = np.array([abs(rabi(line, EJc_of_wc(x), target)[0]) for x in wcs]) * norm
    c = np.array([abs(rabi(line, EJc_of_wc(x), 1-target)[0]) for x in wcs]) * norm * k
    return s, c

def null(line, victim, lo=0.8, hi=4.55):
    xs = np.linspace(lo, hi, 1501)
    v = np.array([rabi(line, EJc_of_wc(x), victim)[0] for x in xs])
    z = np.where(np.diff(np.sign(v)) != 0)[0]
    return [round(float(xs[i]), 3) for i in z]
