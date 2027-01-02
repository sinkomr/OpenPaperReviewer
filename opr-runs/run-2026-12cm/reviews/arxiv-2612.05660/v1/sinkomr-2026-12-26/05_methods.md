# Phase 5: Methods

## Topic 1: Tight-binding analysis

**What the paper does.** Eq. (1) with t0 = -1, t0' = -0.7, t1 = -0.3, theta = 0.5 pi; bulk bands, Berry curvature, clean ribbons (Fig. 2).

**What standard practice requires.** A statement of which perturbations leave edges gapless, tested on more than one termination [C-001, C-002, C-004].

**Assessment.** Sound for the clean ribbons (bulk gap, spin Chern numbers and zigzag branches reproduced). Gap: theta = 0 schematic disagrees with Eq. (1); no edge-potential study, and no termination beyond zigzag and armchair (a bearded edge is not gapless); Cs convention unstated.

**Claims affected.** B-02, B-05, B-08, B-09.

**What would close it.** theta sweep of bulk and edge spectra, with several terminations.

**Reviewer model (used for the numbers in this review).** Zigzag ribbon, sites A0,B1,A1,...,B_N, two layers per site, periodic along a1 = (1,0); Eq. (1) with bond matrices t0 s0, t0' exp(i theta s_y), and M = t1 (i s_y + s_x)/2 along a2 on A and along -a2 on B. Edge spectrum: N = 30-40 rows, states with more than half their weight on the lower half, 1201-2401 momenta. Edge potential: V added to the first site. Code is below.

```python
import numpy as np
s0=np.eye(2); sx=np.array([[0,1],[1,0]]); sy=np.array([[0,-1j],[1j,0]])
t0,t0p,t1=-1.0,-0.7,-0.3
def blocks(k,th,N):
    U=np.cos(th)*s0+1j*np.sin(th)*sy; M=t1/2*(1j*sy+sx)
    H=np.zeros((4*N,4*N),complex)
    A=lambda n:slice(4*n,4*n+2); B=lambda n:slice(4*n-2,4*n)
    for n in range(N):
        H[A(n),B(n+1)]+=t0*s0+t0p*np.exp(-1j*k)*U
        if n: H[A(n),B(n)]+=t0*s0
        if n+1<N: H[A(n+1),A(n)]+=M
    for n in range(1,N): H[B(n),B(n+1)]+=M
    return H+H.conj().T

def widest_gap(V,N=30,nk=1601,half=0.1998):
    E=[]
    for k in np.linspace(0,2*np.pi,nk):
        H=blocks(k,np.pi/2,N); H[:2,:2]+=V*s0
        w,v=np.linalg.eigh(H)
        E+=[e for e,u in zip(w,v.T) if abs(e)<half and np.sum(abs(u[:2*N])**2)>0.5]
    return np.diff(np.r_[-half,np.sort(E),half]).max()
```

| V (both layers), in units of abs(t0) | -4 | -2 | -1.5 | -1 | -0.5 | 0.5 | 1 | 1.5 | 2 | 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| widest edge gap (bulk gap 0.40) | 0.180 | 0.154 | 0.091 | 0.012 | 0.002 | 0.002 | 0.012 | 0.091 | 0.154 | 0.180 |

With V on one layer only, `V*(s0+sz)/2` gives 0.074 at |V| = 1.5 and 0.131 at 2, and `V*(s0-sz)/2` gives 0.004 and 0.019.

Bearded edge: delete the outermost site, `H=blocks(k,np.pi/2,N)[2:,2:]`, V = 0, and count states with more than half their weight on the first half of the remaining components. The widest interval is 0.14 (from |E| = 0.06 to the bulk gap edge at 0.20) for N = 30 and 48; the edge band does not reach the bulk bands.

## Topic 2: Field mapping and k-space data

**What the paper does.** Point source and probe through cavity holes; maps in Figs. 3-5; spin polarization from cavity pressures.

**What standard practice requires.** Instruments, scan grid, sample size, transform and normalization, linewidth, and the phase-resolved two-layer extraction of pseudospin [C-001].

**Assessment.** The measured maps follow the simulated bands. Gap: none of these details is given; no uncertainties; bulk pseudospin not extracted; Fig. 5(b),(c) show one branch per edge.

**Claims affected.** C-03, D-03, D-04, E-01.

**What would close it.** A methods section; raw complex pressure data; both branches in Fig. 5.

## Topic 3: Perturbation and disorder tests

**What the paper does.** One uniform plug row (6 mm) and one random pattern (±4 mm, upper layer, about 7 cells), Fig. 5.

**What standard practice requires.** Ensembles, length dependence and a control [C-005].

**Assessment.** Gap. From the simulated lines the 6 mm plugs shift edge states by 0.03-0.06 kHz of a 0.17 kHz gap. With linear scaling, ±4 mm is a one-layer half-width of about 0.14 |t0|. This mapping is a rough estimate.

Reviewer calculation: two-terminal transmission of one edge (total minus the clean opposite edge) by recursive Green's functions, ribbon of 16 zigzag rows, uniform disorder on the 8 rows nearest the lower edge, E = ±0.1, 100 realizations.

| half-width / abs(t0) | 0.14 | 0.14 | 0.28 | 0.28 | 0.56 | 0.56 |
|---|---|---|---|---|---|---|
| length (cells) | 7 | 40 | 7 | 40 | 7 | 40 |
| same on both layers (conserves s_y) | 1.00 | 0.98 | 0.99 | 0.92-0.93 | 0.94-0.95 | 0.71-0.75 |
| one layer (flips s_y) | 0.82-0.86 | 0.35-0.46 | 0.50-0.57 | 0.04-0.09 | 0.17-0.22 | 0.00 |

The ranges cover either layer and E = ±0.1. Disordering 6 rows (the number in Fig. 5(d)) instead of 8, at 0.14, gives 0.81-0.85 over 7 cells and 0.40-0.51 over 40.

The model has no acoustic loss and nearest-row detail differs from the built structure, so it shows what momentum separation does and does not forbid, not the sample's loss length.

**Claims affected.** D-05, E-05, E-06.

**What would close it.** Transmission against length over many one-layer disorder patterns, with the theta = 0 sample beside it.

## Topic 4: Controls

**What the paper does.** A theta = 0 control is described for edge potentials (p.7).

**What standard practice requires.** The control shown with the result.

**Assessment.** Gap: it is only in Supplemental S6; no control for the disorder test.

**Claims affected.** E-02, E-06, F-01.

**What would close it.** S6 in the main text; the same disorder on both samples.

## Topic 5: Availability and consistency

**What the paper does.** Refers to Supplemental S1-S6; no data or code statement.

**What standard practice requires.** Supplement and data accessible.

**Assessment.** Gap: supplement not posted. Text puts plugs on the upper edge only while both edges' simulated lines shift; Fig. 2 caption gives parameters for (c)-(e) only; "AM" and "PC" are both used for the sample; "gauge filed" (abstract keywords, Fig. 1 caption), "remains challenge".

**Claims affected.** C-01, D-06, E-01, E-02.

**What would close it.** Post the supplement and data; correct the text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, geometry, supplement available | departs | Topic 5; C-01, D-06 |
| P-2 | Uncertainties and calibration | departs | Topic 2; C-04, D-04 |
| P-3 | Control shown | departs | Topic 4; E-02 |
| P-4 | Map processing described | departs | Topic 2 |
| P-5 | Claim strength and prior work | departs | A-03, A-04, F-02 |
| P-6 | Text, figures, caption agree | departs | B-02, E-01; Topic 5 |
| P-7 | Replication stated | departs | Topic 3 |
| P-8 | Edge terminations and potentials | departs | Topic 1; B-09 |
| P-9 | Required symmetry and disorder | departs | Topic 3; D-05 |
| P-10 | Disorder control and ensemble | departs | Topic 3; E-05 |
| P-11 | Pseudospin extraction described | departs | C-03, D-03 |
| P-12 | Spin-Chern convention stated | not enough detail to tell | B-05 |

## Effect on verdicts

No verdict changed.
