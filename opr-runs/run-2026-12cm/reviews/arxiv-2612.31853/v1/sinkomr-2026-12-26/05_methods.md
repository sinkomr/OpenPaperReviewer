# Methods deep-dive

## Topic 1: STS normalization and flat-band identification

**What the paper does.** Spectra and maps divided by a bare-Cu spectrum (Eq. 1); flat-band energy taken from the innermost-site peak (Fig. 3).

**What standard practice requires.** A stated reference position, setpoint and modulation; normalized site spectra compared with a broadened model, as in [C-002].

**Assessment.** Gap: no setpoint, modulation, temperature or reference position is given; three different energies act as the 3.1 nm flat band. The 1/a² shift of the peak is a sound internal check.

**Claims affected.** A-02, C-02, C-08.

**What would close it.** State the acquisition parameters and the rule for the flat-band energy.

## Topic 2: Conductance maps and contrast metric

**What the paper does.** Maps at chosen energies; Csite averaged over innermost sites with standard errors (Figs. 2f, 3j-l).

**What standard practice requires.** Unclipped or stated colour limits; maps at flat and dispersive energies compared with calculated ones [C-002].

**Assessment.** Sound: Csite is a simple, repeatable measure with errors, and is shown against bias. Gap: 0.7-1.3 scale clips peaks near 1.85; dispersive maps for Fig. 3 are only in S5; the Fig. 2e distance axis disagrees with the scale bar.

**Claims affected.** B-03, B-06, C-07.

**What would close it.** Show full-range maps and calculated counterparts.

## Topic 3: CLS model and LDOS construction

**What the paper does.** Gaussian hexagon states with alternating sign; intensities of all 0/1 combinations summed (Eqs. 2, 3).

**What standard practice requires.** LDOS from an orthonormal set of eigenstates of the finite lattice; Bergman et al. give the states and their counting [C-001].

**Assessment.** Gap: the sum over non-orthogonal, overcomplete combinations is not a LDOS. See the calculation below.

**Claims affected.** B-01, B-07, D-02, D-05.

**What would close it.** Use the flat-band projector, ideally within a broadened full tight-binding or muffin-tin calculation.

**Review calculation.** 7-hexagon, 30-site NN kagome flake; flat states = eigenvectors of the adjacency matrix at eigenvalue -2. It finds 7 states, 6 after removing an inner site. Flat-band weight per site (mean 1): exact 1.29, 1.26, 0.82, 0.82 on the four radial shells; paper recipe 1.06, 1.04, 0.97, 0.97 with each combination normalized, and 1.00 on all four with one common constant. Vacancy, exact: nearest neighbours -24 to -27 %; six of the ten sites at 1.73 and 2 NN distances -18 to -32 %. Vacancy, recipe normalized per combination: under 3 % out to 2 NN distances and up to 6 % farther out; with one common constant: no change on any remaining site beyond an overall factor. Eq. 3 does not say which is meant. The script's vacancy part uses the normalized reading. The script is given so that it can be rerun (Python with NumPy):

```python
import numpy as np, itertools
# Kagome flake of 7 hexagons; NN distance 1. Hexagon centres on a triangular lattice of spacing 2.
a1=np.array([2,0.]); a2=np.array([1,np.sqrt(3)])
cent=[np.zeros(2)]+[2*np.array([np.cos(t),np.sin(t)]) for t in np.arange(6)*np.pi/3]
sites=[];hexes=[]
for c in cent:
    h=[]
    for k in range(6):
        p=c+np.array([np.cos(k*np.pi/3+np.pi/6*0),np.sin(k*np.pi/3)])
        for i,s in enumerate(sites):
            if np.linalg.norm(s-p)<1e-6: h.append(i);break
        else: sites.append(p);h.append(len(sites)-1)
    hexes.append(h)
sites=np.array(sites);n=len(sites)
D=np.linalg.norm(sites[:,None]-sites[None],axis=2); A=(abs(D-1)<1e-6).astype(float)
V=np.zeros((n,7))
for j,h in enumerate(hexes):
    for k,i in enumerate(h): V[i,j]=(-1)**k
print('sites',n,'bonds',int(A.sum()/2),'residual |(A+2)V|',np.abs((A+2*np.eye(n))@V).max())
def proj(M):
    w,v=np.linalg.eigh(M); f=v[:,abs(w+2)<1e-8]; return f
F=proj(A); print('flat states',F.shape[1])
rho=(F**2).sum(1)
C=np.array(list(itertools.product([0,1],repeat=7))).T[:,1:]
def recipe(cols):
    W=V@cols; nr=np.linalg.norm(W,axis=0); keep=nr>1e-9
    return ((W[:,keep]/nr[keep])**2).sum(1), ((W[:,keep])**2).sum(1)
def norm(x): return x/x.mean()
r_n,r_u=recipe(C)
rad=np.round(np.linalg.norm(sites,axis=1),3)
for R in np.unique(rad):
    m=rad==R; print('r=%.3f n=%d projector %.3f  recipe(normalised) %.3f  recipe(unnorm) %.3f'%(R,m.sum(),norm(rho)[m].mean(),norm(r_n)[m].mean(),norm(r_u)[m].mean()))
# vacancy at an inner site
v=hexes[0][0]; keep=np.arange(n)!=v
Fv=proj(A[np.ix_(keep,keep)]); print('vacancy flat states',Fv.shape[1])
rv=np.zeros(n); rv[keep]=(Fv**2).sum(1)
W=V@C; Ck=C[:,abs(W[v])<1e-9]; W=V@Ck; W=W[:,np.linalg.norm(W,axis=0)>1e-9]
print('surviving combos',W.shape[1],'rank',np.linalg.matrix_rank(W))
rvp=((W/np.linalg.norm(W,axis=0))**2).sum(1)
d_true=rv-rho; d_rec=norm(rvp)*rho.mean()-norm(r_n)*rho.mean()
dist=np.round(D[v],3)
for R in np.unique(dist):
    m=dist==R; print('dist %.3f n=%d  projector drho %s'%(R,m.sum(),np.round(d_true[m],3)))
    print('   recipe drho',np.round(d_rec[m],3))

print('=== real-space Gaussian version (orbital overlap ignored in H), sigma in units of NN distance')
Pm=F@F.T; Pv=np.zeros((n,n)); Pv[np.ix_(keep,keep)]=Fv@Fv.T
def rec(M):
    W=V@M; W=W[:,np.linalg.norm(W,axis=0)>1e-9]; W=W/np.linalg.norm(W,axis=0); return (W@W.T)*7/W.shape[1]
Rm=rec(C); Rv=rec(Ck)*6/7
for sig in (0.25,0.3,0.4):
    def rho_at(P,r,mask=None):
        g=np.exp(-((sites-r)**2).sum(1)/(2*sig**2))
        if mask is not None: g=g*mask
        return g@P@g
    nn=[i for i in range(n) if abs(D[v,i]-1)<1e-6]
    bv=[(sites[v]+sites[i])/2 for i in nn]
    bn=[(sites[i]+sites[j])/2 for i in nn for j in nn if i<j and abs(D[i,j]-1)<1e-6]
    for lab,pts in (('vac-NN bonds',bv),('NN-NN bonds',bn),('NN sites',[sites[i] for i in nn])):
        for name,P0,P1 in (('projector',Pm,Pv),('recipe',Rm,Rv)):
            b=np.mean([rho_at(P0,p) for p in pts]); a=np.mean([rho_at(P1,p,keep.astype(float)) for p in pts])
            print('sig %.2f %-13s %-9s before %.3f after %.3f delta %+.3f'%(sig,lab,name,b,a,a-b))
print('=== relative change per site, projector vs recipe')
r0=norm(r_n)*rho.mean()
for i in np.argsort(D[v],kind='stable'):
    if i!=v and abs(d_true[i])>0.02: print('dist %.3f before %.3f projector %+.0f%%  recipe %+.1f%%'%(D[v,i],rho[i],100*d_true[i]/rho[i],100*d_rec[i]/r0[i]))
```

## Topic 4: Hopping fits and widths

**What the paper does.** t, NNN hopping and FWHM quoted (p. 8).

**What standard practice requires.** Fit curves, model and uncertainties shown [C-002].

**Assessment.** Gap: none shown. The t values pass a 1/a² and a peak-to-dip consistency check.

**Claims affected.** C-03, C-04, C-05, C-06.

**What would close it.** Show fits with uncertainties.

## Topic 5: Vacancy difference maps and controls

**What the paper does.** Added CO removes a site; pristine maps subtracted from defect maps (Fig. 4).

**What standard practice requires.** Alignment and scaling stated; same subtraction at a dispersive energy; noise floor from a repeat scan.

**Assessment.** Gap: colour scales of the subtracted maps and their parents are inconsistent with a near-zero difference; no control energy; no noise floor. Building vacancies at two spacings is a sound design.

**Claims affected.** D-04, D-05, D-06.

**What would close it.** Disclose the subtraction steps and add the controls.

## Topic 6: Availability and supplementary material

**What the paper does.** Nine supplementary figures are cited; none supplied; no data or code statement.

**What standard practice requires.** Supplement posted with the preprint; data for main figures deposited.

**Assessment.** Gap: all-site spectra, first-principles check, dispersive maps and vacancy spectra cannot be seen.

**Claims affected.** A-03, B-08, C-01, C-07.

**What would close it.** Post the supplement and the map arrays.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | analysis reproducible from text | departs | Topics 1, 4, 6 |
| P-3 | uncertainties on fitted values | departs | C-03, C-05; Topic 4 |
| P-4 | control where signature absent | departs | C-07, D-05; Topic 5 |
| P-5 | protection against expectation | not enough detail to tell | Topic 5 |
| P-6 | alternatives tested | departs | B-07, D-05, D-06 |
| P-7 | processing steps described | departs | D-04; Topics 2, 5 |
| P-8 | unprocessed data and robustness | departs | D-04; Topic 6 |
| P-9 | conclusions matched to evidence | departs | B-07, C-09, D-05 |
| P-10 | values beyond established limits | complies | C-02, C-03 |
| P-11 | internal agreement of values | departs | B-06, C-08, D-04 |
| P-12 | separate panels, separate data | not enough detail to tell | Topic 5: defect-free areas of 3i and 4h correlate (r = 0.99) as expected for like lattices; fine-grain correlation is low (0.22) at 4.4 nm and is inflated by edges at 3.1 nm |
| P-13 | sample numbers and scatter | not enough detail to tell | Topic 2; one lattice per condition appears |
| P-14 | Cu-normalized spectra against model | departs | A-02; model line shown for one site only |
| P-15 | maps against calculated maps | departs | B-07, C-07; Topic 2 |
| P-16 | NNN and overlap in model | not enough detail to tell | C-04; Topic 4 |
| P-17 | LDOS from orthonormal states | departs | B-01, D-02; Topic 3 |

## Effect on verdicts

No verdict changed.
