# Phase 5: Methods deep-dive

## Topic 1: Growth and structure

**What the paper does.** MBE on graphene/SiC; LEED, XPS, STM, nc-AFM, DFT overlay (pp. 4–6, 15–16).

**What standard practice requires.** Composition and structure from independent probes.

**Assessment.** Sound for the reconstruction and its direction. Gap: no XPS ratio value or uncertainty; DFT settings not given.

**Claims affected.** A-02, A-05, A-07

**What would close it.** Ratio with uncertainty; DFT inputs.

## Topic 2: STS acquisition and reproducibility

**What the paper does.** Lock-in STS at 0.4 K, Vmod 0.8 mV, both edges and maps (Figs. 2, S10).

**What standard practice requires.** Counts of ribbons and spectra; edge maps over lengths longer than the relevant wavelength; a control edge.

**Assessment.** Sound: both edges of the ribbon and maps are shown. Gap: 1.6 nm along-edge linecut, no counts, no unreconstructed control, Fig. 3 ribbon unspecified, different energies in Figs. 2d and 3a.

**Claims affected.** B-04, B-06, B-08, D-07

**What would close it.** Long linecuts, several lengths and widths, a control.

## Topic 3: Magnetic-field analysis

**What the paper does.** Gaussian fits of P1 and P2, linear slopes (Fig. 3c–e).

**What standard practice requires.** Fitted positions consistent with derived splittings; all claimed peaks fitted; g factors stated.

**Assessment.** Gap: Figs. 3c and 3d,e disagree; P3–P5 not analysed; fit windows and error origin unstated; g not stated [C-009].

**Claims affected.** C-01, C-02, C-03

**What would close it.** Table of fitted positions and a refit.

## Topic 4: Tight-binding model

**What the paper does.** BHZ lattice with σx⊗τx potentials, Vx cosine along x and uniform Vy (Eqs. 1–14).

**What standard practice requires.** Perturbations with the stated symmetry and the measured period; parameters fixed independently [C-002].

**Assessment.** Gap: the potentials break time-reversal symmetry; Vy is not periodic; the 4 nm period along the edge is not in the structure, and its mini-gaps would not open for a time-reversal-even potential; V = 5 meV is chosen. The finite-size part (V = 0) is sound and reproduced.

**Claims affected.** D-05, D-06, D-08, D-10, E-01

**What would close it.** A time-reversal-even perturbation derived from the DFT structure with its true periodicity.

## Topic 5: Mechanism discrimination

**What the paper does.** Width comparison (two widths), Fourier test for order.

**What standard practice requires.** Temperature dependence, power law, width series [C-004] [C-005] [C-006].

**Assessment.** Gap: interaction anomalies and finite-length confinement are not tested.

**Claims affected.** D-04, D-09, D-11

**What would close it.** Temperature and length series.

## Topic 6: Supplement and data availability

**What the paper does.** Data on request; no code; S1–S18 not in the arXiv version.

**What standard practice requires.** Code for a model-based mechanism; supplementary data available.

**Assessment.** Gap for this review: supplement not obtained; no code.

**Claims affected.** B-01, B-07, B-08, D-01, D-04, D-09

**What would close it.** Deposit code and fitted data; supplement with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on quantities | departs | B-01, C-03 |
| P-3 | control without the effect | departs | D-07 |
| P-4 | alternatives tested by measurement | departs | D-11 |
| P-5 | processing described and robust | not enough detail to tell | Topic 3 |
| P-6 | evidence proportionate to claim | departs | A-01, E-01 |
| P-7 | conclusions match results | departs | D-07, E-02 |
| P-8 | consistency across figures | departs | B-01, B-04, B-07 |
| P-9 | derived numbers recomputable | departs | C-02, C-03 |
| P-10 | counts of ribbons and spectra | departs | Topic 2 |
| P-11 | correlation zero-bias anomaly excluded | departs | D-11 |
| P-12 | width law tested | departs | D-04 |
| P-13 | finite-length confinement excluded | departs | B-06 |
| P-14 | field test discriminates helicity | departs | C-04, C-05 |
| P-15 | model symmetry and period | departs | D-05, D-06 |

## Effect on verdicts

No verdict changed.

## Reviewer's model check

Calculation by the reviewer from Eqs. (1)–(10) with the Fig. 4 parameters (numpy). The hopping matrices of Eq. (8) were reconstructed from the extracted layout. The check of the reconstruction is that it reproduces the paper's 19.5 meV finite-size gap at 5.52 nm, the mini-gaps near ±22 meV and the 5 meV scale of Fig. 4h.

Output:

| Vx, Vy (meV) | time-reversal violation, max norm (meV) | levels nearest 0 at k=0, 17.94 nm (meV) | gaps at 17.94 nm and 41.4 nm |
|---|---|---|---|
| 0, 0 | 0 | ±0.05 | none (finite size only) |
| 5, 0 | 10 | ±0.05 | ±(19.2 to 24.2) only |
| 0, 5 | 10 | ±5.0 | −5 to +5 |
| 5, 5 | 20 | ±4.9 | −4.9 to +4.9 and ±(19.8 to 24.8) |

The unperturbed lattice has two on-site antiunitary symmetries: iσy K (squares to −1, physical time reversal; σx⊗τx is odd under it) and one that squares to +1 (σx⊗τx is even under it). Only the first gives Kramers degeneracy.

Phase 7 repeated the calculation with separately written code. It confirmed the parity of σx⊗τx, the 10 meV gap from Vy alone at 41.4 nm, and that iσy⊗τz K is not a symmetry of the hoppings. It also replaced σx⊗τx by time-reversal-even operators (identity, τx, τz, σx,y,z⊗τy) with the same Vx = Vy = 5 meV and cosine: none opens a gap at the reduced-zone boundary, where Kramers pairs stay degenerate.

Script (bhz.py):

```python
import numpy as np
s0=np.eye(2); sx=np.array([[0,1],[1,0]]); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1])
t=70.; lam=70.; M=70.; a=0.4; nx=10
K=np.kron
h0=K(s0,np.diag([M-4*t,-M+4*t])).astype(complex)
# Eq. (8): spin blocks (up, down)
tx=np.block([[np.array([[t,-.5j*lam],[-.5j*lam,-t]]),np.zeros((2,2))],[np.zeros((2,2)),np.array([[t,.5j*lam],[.5j*lam,-t]])]])
b=np.array([[t,-.5*lam],[.5*lam,-t]])
ty=np.block([[b,np.zeros((2,2))],[np.zeros((2,2)),b]])
V=K(sx,sx)
def H(k,Ny,Vx,Vy):
    n=4*Ny*nx; h=np.zeros((n,n),complex)
    idx=lambda jx,jy: slice(4*(jx*Ny+jy),4*(jx*Ny+jy)+4)
    for jx in range(nx):
        for jy in range(Ny):
            h[idx(jx,jy),idx(jx,jy)]+=h0+(Vy+Vx*np.cos(2*np.pi*jx/nx))*V
            j2=(jx+1)%nx
            ph=np.exp(1j*k*a*nx) if jx==nx-1 else 1
            h[idx(jx,jy),idx(j2,jy)]+=tx*ph
            h[idx(j2,jy),idx(jx,jy)]+=(tx*ph).conj().T
            if jy<Ny-1:
                h[idx(jx,jy),idx(jx,jy+1)]+=ty
                h[idx(jx,jy+1),idx(jx,jy)]+=ty.conj().T
    return h
def trs_error(Ny,Vx,Vy,k=0.31):
    U=K(np.eye(Ny*nx),K(1j*sy,s0))
    return np.abs(U@H(-k,Ny,Vx,Vy).conj()@U.conj().T-H(k,Ny,Vx,Vy)).max()
def gaps(Ny,Vx,Vy,nk=81,window=45):
    ks=np.linspace(-np.pi/(nx*a),np.pi/(nx*a),nk)
    E=np.array([np.linalg.eigvalsh(H(k,Ny,Vx,Vy)) for k in ks])
    bands=sorted((E[:,i].min(),E[:,i].max()) for i in range(E.shape[1]))
    out=[]; top=bands[0][1]
    for lo,hi in bands[1:]:
        if lo-top>0.15 and abs(top)<window and abs(lo)<window: out.append((round(float(top),2),round(float(lo),2),round(float(lo-top),2)))
        top=max(top,hi)
    return out
if __name__=="__main__":
    print("TRS violation max|T H(-k) T^-1 - H(k)| (meV):")
    for Vx,Vy in [(0,0),(5,0),(0,5),(5,5)]: print((Vx,Vy),round(float(trs_error(13,Vx,Vy)),3))
    for Ny in (13,30):
        for Vx,Vy in [(0,0),(5,0),(0,5),(5,5)]:
            E0=np.linalg.eigvalsh(H(0,Ny,Vx,Vy)); near=np.sort(E0[np.argsort(np.abs(E0))[:4]])
            print("Ny",Ny,"width nm",round(Ny*1.38,2),"Vx,Vy",(Vx,Vy),"levels nearest 0 at k=0:",np.round(near,3),"gaps (lo,hi,size):",gaps(Ny,Vx,Vy,nk=41))
```

Symmetry search (trs.py, run beside bhz.py):

```python
import numpy as np, sys
sys.path.insert(0,'.')
from bhz import h0,tx,ty,V
# all on-site 4x4 U with U M* = M U for on-site, hopping and reverse-hopping matrices
I=np.eye(4)
rows=[np.kron(I,M.conj().T)-np.kron(M,I) for M in (h0,tx,tx.conj().T,ty,ty.conj().T)]
_,s,Vh=np.linalg.svd(np.vstack(rows))
null=Vh[s<1e-8].conj()
print("number of independent antiunitary on-site symmetries:",len(null))

B=[v.reshape(4,4) for v in null]; B=[U/np.abs(U).max() for U in B]
print(np.round(B[0],3)); print(np.round(B[1],3))

A=B[0]/B[0][2,0]; C=B[1]/B[1][0,2]
for sgn in (1,-1):
    U=A+sgn*C
    X=U@V.conj()@np.linalg.inv(U)
    print("sign",sgn,"U U* = -1:",np.allclose(U@U.conj(),-np.eye(4)),"U U* = +1:",np.allclose(U@U.conj(),np.eye(4)),"V odd:",np.allclose(X,-V),"V even:",np.allclose(X,V))
```
