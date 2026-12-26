# Phase 5: Methods deep-dive

## Topic 1: Spectroscopy and data processing

**What the paper does.** Single-tone and power-dependent two-tone spectroscopy (Figs. 2–5). Fig. 3a contrast is rescaled at each flux and peaks are extracted as dots.

**What standard practice requires.** Stated contrast scaling and peak extraction; unprocessed traces.

**Assessment.** Sound in design: the power dependence (Figs. 4, S5) is a good guard against multiphoton lines, and the resonator doublets are a clean second probe. Gap: peak extraction is not described, no powers are given for Fig. 3, no linewidths or frequency uncertainties.

**Claims affected.** C-05, D-01, D-02, D-06

**What would close it.** Describe extraction and give line fits.

## Topic 2: Device characterization

**What the paper does.** C is simulated (Eqs. S2, S3); EJ is fitted to spectra; no junction resistances, areas or spread.

**What standard practice requires.** A symmetry claim resting on equal junctions needs the junction energies and their spread [C-005], [C-002].

**Assessment.** Gap. Harmonic estimate by this review (independent Gaussian spread in EJ, 100 samples, flux 1/3, EJ = 68 GHz): spread 0.1%, 0.3%, 1%, 2%, 3% gives median well-depth spread 0.22, 0.62, 2.2, 4.7, 6.4 GHz and median lowest-mode spread between wells 20, 57, 140, 273, 403 MHz. The data's fine structure (30–110 MHz) includes a tunneling part and so does not fix the spread; if the four lines of Fig. 4a (span 0.11 GHz) are the four wells, spread much above 1% is disfavoured.

**Claims affected.** B-08, C-04, D-04

**What would close it.** Junction resistance statistics; fit with free junction energies.

## Topic 3: Theory: harmonic, NN-VMC and an independent diagonalization

**What the paper does.** Harmonic normal modes (EJ = 63 GHz) and NN-VMC (EJ = 68 GHz) with symmetrized C.

**What standard practice requires.** A variational excited-state method applied to a new problem is checked against an exact solver where one is feasible.

**Assessment.** Gap in the paper, closed here for selected fluxes. The review diagonalized Eq. 1 with Eq. S3 and EJ = 68 GHz in a truncated charge basis (code below). Basis size 1.2 million states (R = 5); convergence checked up to 3.1 million (R = 6). At R = 5 lines near 5 GHz are within about 0.01 GHz of the R = 6 values and lines near 11 GHz are about 0.2 GHz high.

| Φ/Φ0 | Lowest strong transitions from the ground manifold (GHz) | Ground splitting (MHz) | R |
|---|---|---|---|
| 0 | 10.87, 10.93, 10.94, 11.30 | single ground state | 6.0 |
| −0.267 | about 5.03–5.15 and 6.80–6.95 | up to 9 | 5.0 |
| −0.28 | about 4.98–5.10 and 6.78–6.94 | up to 9 | 5.0 |
| −0.3203 | about 5.23, 5.26, 5.30 | up to 6 | 5.0 |
| −1/3 | 12 levels from 5.43 to 5.56 | up to 7 | 6.0 (levels), 5.0 (lines) |
| −0.38 | 4.68, 5.36 | 22 | 5.0 |
| −0.3942 | 4.38, 5.34 | 38 | 5.0 |
| −0.5 | 3.55, 5.44 | 152 | 5.0 |

The review's harmonic code gives the paper's harmonic values (5.71 and 5.82 GHz at flux 1/3 with EJ = 63 GHz), which checks the setup. NN-VMC agrees with these values to about 0.1 GHz at most points; at flux 1/3 it has points up to about 0.2 GHz above the highest exact level. The exact results support the paper's tunneling reading of the two bands below CGS.

**Claims affected.** B-03, B-06, B-07, C-02, C-06, C-07

**What would close it.** Benchmark NN-VMC against diagonalization; report number of states and optimizer settings.

### Code used for Topic 3

Python 3 with numpy and scipy. `ed.py` (model, minima, normal modes):

```python
"""Exact diagonalization of the waffle Hamiltonian (paper Eqs. 1, S1, S3, S6); energies in GHz (E/h)."""
import sys, numpy as np
from scipy import fft
from scipy.optimize import minimize
from scipy.sparse.linalg import LinearOperator, eigsh

C3 = np.array([[214.77,-44.90,-47.49,-25.5,-25.5,-25.5],[-44.90,191.28,-44.98,-25.5,-25.5,-25.5],
    [-47.49,-44.98,212.40,-25.5,-25.5,-25.5],[-25.5,-25.5,-25.5,208,-50,-50],
    [-25.5,-25.5,-25.5,-50,208,-50],[-25.5,-25.5,-25.5,-50,-50,208]])
K = 2*1.602176634e-19**2/6.62607015e-34/1e-15/1e9      # 2e^2/h in GHz*fF
P = np.vstack([np.zeros(5), np.eye(5)])                 # node phases from x (theta1 = 0)
M = np.vstack([-np.ones(5), np.eye(5)])                 # node charges from m (total charge 0)
T = K*M.T@np.linalg.inv(C3)@M                           # kinetic form m^T T m
J = [(i, a) for a in range(3) for i in range(3)]
D = np.array([P[i]-P[3+a] for i, a in J])
def off(phi): return np.array([2*np.pi*phi*i*a for i, a in J])

def V(x, phi, EJ): return -EJ*np.cos(D@x+off(phi)).sum()
def grad(x, phi, EJ): return EJ*D.T@np.sin(D@x+off(phi))
def hess(x, phi, EJ): return (D.T*(EJ*np.cos(D@x+off(phi))))@D

def minima(phi, EJ, n=600, seed=1):
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        r = minimize(V, rng.uniform(-np.pi, np.pi, 5), args=(phi, EJ), jac=grad, method="BFGS")
        if np.linalg.eigvalsh(hess(r.x, phi, EJ)).min() <= 0: continue
        if not any(np.abs(np.angle(np.exp(1j*(r.x-y)))).max() < 1e-2 for y, _ in out):
            out.append((r.x, r.fun))
    return sorted(out, key=lambda t: t[1])

def modes(x, phi, EJ):
    # H = m^T T m + x^T H x/2 with [x,m]=i  ->  omega^2 = eig(2 T H)
    return np.sqrt(np.sort(np.linalg.eigvals(2*T@hess(x, phi, EJ)).real))

```

`basis.py` (charge covariance used to truncate the basis):

```python
import numpy as np, ed
from scipy.linalg import sqrtm
def charge_cov(phi):
    x=ed.minima(phi,68,n=80)[0][0]; H=ed.hess(x,phi,68); T=ed.T
    # H_op = m^T T m + x^T H x/2 ; ground-state <m m^T>
    A=2*T; Ah=np.real(sqrtm(A)); Aih=np.linalg.inv(Ah)
    W=np.real(sqrtm(Ah@H@Ah))           # frequencies
    return 0.5*Aih@W@Aih
S = sum(charge_cov(p) for p in (0, -1/3, -0.38, -0.5))/4
```

`sp.py` (sparse diagonalization; `solve(build(R), phi, 68, k)`):

```python
"""Charge-basis exact diagonalization, basis truncated to the ellipsoid m^T S^-1 m <= R^2."""
import numpy as np, scipy.sparse as sps
from scipy.sparse.linalg import eigsh
import ed
from basis import S

Si = np.linalg.inv(S)
def basis(R):
    Lim = [int(R*np.sqrt(S[i, i])) for i in range(5)]
    grids = [np.arange(-l, l+1, dtype=np.int16) for l in Lim]
    out = []
    rest = np.stack(np.meshgrid(*grids[1:], indexing="ij"), -1).reshape(-1, 4)
    for a in grids[0]:
        m = np.column_stack([np.full(len(rest), a, np.int16), rest]).astype(np.float64)
        keep = np.einsum("ni,ij,nj->n", m, Si, m) <= R*R
        out.append(m[keep].astype(np.int32))
    return np.vstack(out), np.array(Lim)

def build(R):
    m, Lim = basis(R)
    base = 2*Lim+3
    mult = np.concatenate([np.cumprod(base[::-1])[::-1][1:], [1]]).astype(np.int64)
    key = (m+Lim+1).astype(np.int64)@mult       # ascending by construction
    n = len(m)
    hops = []
    for d in ed.D.astype(int):                  # e^{+i d.x} raises m by d
        k2 = key + d@mult
        idx = np.minimum(np.searchsorted(key, k2), n-1)
        ok = key[idx] == k2
        hops.append((idx[ok], np.nonzero(ok)[0]))
    kin = np.einsum("ni,ij,nj->n", m.astype(float), ed.T, m.astype(float))
    return n, kin, hops

def matrix(built, phi, EJ):
    n, kin, hops = built
    r = [np.arange(n)]; c = [np.arange(n)]; v = [kin.astype(np.complex128)]
    for (to, fr), delta in zip(hops, ed.off(phi)):
        amp = -0.5*EJ*np.exp(1j*delta)
        r += [to, fr]; c += [fr, to]
        v += [np.full(len(to), amp), np.full(len(to), np.conj(amp))]
    return sps.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(n, n))

def solve(built, phi, EJ, k, tol=1e-9, vec=False):
    H = matrix(built, phi, EJ)
    out = eigsh(H, k=k, which="SA", ncv=max(2*k+20, 60), tol=tol, return_eigenvectors=vec)
    if not vec: return np.sort(out)
    w, v = out; o = np.argsort(w); return w[o], v[:, o]
```

## Topic 4: Comparison of theory and data

**What the paper does.** Side-by-side panels with different horizontal axes (flux and field); EJ adjusted for each theory.

**What standard practice requires.** Overlay, residuals, and a statement of which parameters were fitted to which data.

**Assessment.** Gap. Structure agrees well; numbers differ by about 0.1 GHz near the dome and about 0.5 GHz at flux −0.39 to −0.5.

**Claims affected.** B-04, B-05, C-04

**What would close it.** Overlay with residuals and independent EJ.

## Topic 5: Controls, replication and line counting

**What the paper does.** Power dependence; fluxes above and below CGS; a second device.

**What standard practice requires.** A control where the signature should be absent, and replication of the decisive features.

**Assessment.** Partly sound: the two-well side is a useful comparison for the resonator doublet. Gap: fine structure and doublet merging are shown for one device; counting fails at the CGS point.

**Claims affected.** C-06, C-09, D-06

**What would close it.** Same measurements on the second device; a direct probe of the wells.

## Topic 6: Availability

**What the paper does.** No data or code availability statement.

**What standard practice requires.** Data and code for the main results in a repository.

**Assessment.** Gap; the NN-VMC settings are also incomplete (number of states, samples, optimizer).

**Claims affected.** B-07

**What would close it.** Deposit data, extracted peaks and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Consistency across paper | departs | C-12 |
| P-3 | Derived numbers recomputable | departs | C-10; A-03, A-05 comply |
| P-4 | Figures show stated content | departs | B-03, B-04; Topic 4 |
| P-5 | Control where effect absent | complies | D-01; Topic 5 |
| P-6 | Alternatives tested by measurement | departs | C-04, C-06, C-09 |
| P-7 | Independent lines of evidence | complies | D-05; C-09 |
| P-8 | Conclusions matched to results | departs | A-01, D-07, D-08 |
| P-9 | Processing steps described | departs | Topic 1 |
| P-10 | Devices and replication | departs | D-06 |
| P-11 | Uncertainties and calibration | departs | Topics 1, 4 |
| P-12 | Junction energies and spread | departs | Topic 2; D-04 |
| P-13 | Symmetry conditions checked | departs | C-04, D-04, D-07 |
| P-14 | Variational spectrum independently checked | departs | Topic 3; B-06, B-07 |

## Effect on verdicts

No verdict changed.
