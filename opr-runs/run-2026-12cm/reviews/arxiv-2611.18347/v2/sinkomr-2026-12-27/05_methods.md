# Phase 5: Methods deep-dive

## Topic 1: Resonant scattering data and peak extraction

**What the paper does.** Temperature maps of I(2θ) with derived peak positions (Figs. 2, 3, S5), from two beamlines.

**What standard practice requires.** Intensity profiles or 2D patterns for any new set of reflections, with background and a stated way of extracting positions, as in the measured ratios of [13] [C-001].

**Assessment.** Gap. No I(q) profile, colour scale, background treatment, polarisation, or intensity table is given, although Figs. S7 and S8 quote measured ratios of 4 and 0.4. The positions for SmC4, SH and DH are clear in the maps.

**Claims affected.** C-05, C-06, D-05, D-08.

**What would close it.** Profiles at fixed temperature for m = 16 and 18 with the fitted peaks and their uncertainties.

## Topic 2: Structural model

**What the paper does.** Extends the two-dipole structure factor of [13] by a parameter γ (main text p. 12; SI section 2).

**What standard practice requires.** A full statement of the scatterer positions and chirality pattern, and the predicted intensities at every order in the measured range [C-001].

**Assessment.** Gap. The arm positions within a layer are not stated; only the i = 1 reflections are treated; α and θ are not measured; the heterochiral pattern is not specified. This review rebuilt the model (script below): the two arms d0/2 apart as in [13], in the order that reproduces the SI's homochiral curves (arm with −α at z − d0/2 relative to the arm with +α), uniaxial dipoles diag(1,1,−2), Dmitrienko intensities for unpolarised light, averaged over azimuth. It reproduces the homochiral curves of Fig. S8 (for example Imm/Ipp = 3.96 at α = 0.08, θ = 10°; the C2 maximum 4.5 near C2 = −2.5; zeros at C2 = 0.6 and C4 = −0.6). It does not reproduce the SI's heterochiral limit for adjacent-layer alternation; opposite tips on layers 1 and 3 do reproduce the SI's heterochiral Imm/Ipp curves (at most about 1.5), though not its inner-peak curves. The Phase 7 check repeated the calculation with a separately written structure factor and obtained the same ratios.

Recomputed values (α = 0.08, θ = 10°, ε = 0.62, γ = 1.14, d0 = 38.6 Å), relative to Ipp:

| Case | Imm | Ipm | Imp |
|---|---|---|---|
| observed (SI) | ≈4 | ≈0.4 | not visible |
| homochiral, C = (0, π, 0) | 3.96 | 0.13 | 0.36 |
| adjacent-layer alternating, C = (0, π, 0) | 3.96 | 0.35 | 0.20 |
| homochiral, C4 = C2 + π (SH/SmC4 family) | 3.96 | 1.57 | 4.16 |
| layers 1 and 3 opposite (tips + + − −), C = (0, π, 0) | 1.52 | 0.17 | 0.15 |

Other orders, homochiral C = (0, π, 0), relative to Ipp: q/q4 = a − b (2θ 3.5°) 3.2; a + b (9.4°) 0.23; 2 − a − b (23.3°) 0.35; 2 − a + b (29.4°) 3.7, where a = 2ε/π and b = γ/2π. At 29.4° the value is 0.99, 1.8 and 3.7 for arm separations of 0, d0/4 and d0/2; it is 0.72 for adjacent-layer alternation and 0.32 for C = (0, π, π).

**Claims affected.** D-05 to D-09, E-01.

**What would close it.** Release of the model code and a predicted I(q) over 4–40° overlaid on data.

## Topic 3: Phase identification and thermal data

**What the paper does.** DSC at 10 K/min, optics and birefringence; Tables S12–S15; Fig. 1.

**What standard practice requires.** One value per transition across table and figure, with the method named for each.

**Assessment.** Partly sound: the coarse diagrams rest on many homologues and more than one method. Gaps: Table S12 row m = 16 disagrees with Fig. S5 and Fig. 1a; the SmC4 onset at m = 18 is 145 °C in Table S12 and about 138 °C in Fig. S4b; Table S14 gives N = 117 °C below SmA = 173 °C for m = 12 (probably 177); SmY and SmCSRe are not described; several windows are 1–3 K wide with no error stated.

**Claims affected.** A-01, A-06, A-08, C-03, C-07.

**What would close it.** Corrected tables with heating or cooling and method per entry.

## Topic 4: Optics and wedge cells

**What the paper does.** Textures, birefringence, tilt and wedge cells (Figs. 3c, 4, 5, S3).

**What standard practice requires.** Consistent statements of optical symmetry, with homeotropic or conoscopic evidence.

**Assessment.** Sound for the wedge-cell geometry (stripe periods agree with tan α and the bilayer). Gap: SmC4 is called uniaxial in the Fig. 3 caption and biaxial on p. 8.

**Claims affected.** C-09, C-10, D-01.

**What would close it.** A homeotropic SmC4 texture for CT4O2Me.18.

## Topic 5: Reproducibility and availability

**What the paper does.** DSC on two aliquots; no number of RSoXS runs, heating/cooling direction or data statement.

**What standard practice requires.** Statement of replicates for a new phase and access to data.

**Assessment.** Gap. The second compound (m = 16) is a useful partial replication. Synthesis and characterisation are reported in detail.

**Claims affected.** C-05, D-03, E-06.

**What would close it.** Heating and cooling runs through the window, and deposited scattering data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | model code and specification | departs | Topic 2 |
| P-3 | uncertainties on q, ε, γ | departs | D-05 |
| P-4 | q and temperature calibration | not enough detail to tell | Topic 1 |
| P-5 | consistent values everywhere | departs | Topic 3; C-07 |
| P-6 | derived numbers recompute | departs | A-05, A-06, B-02, D-09 |
| P-7 | figures match text | departs | C-05; D-08 (Fig. S8f) |
| P-8 | separate panels, separate data | complies | no repeated panels noticed on viewing |
| P-9 | comparison without the effect | complies | neighbouring phases, Fig. 3 |
| P-10 | alternatives tested by measurement | departs | D-01, D-03 |
| P-11 | evidence proportionate | departs | D-03, E-02 |
| P-12 | conclusions match results | departs | E-05 |
| P-13 | processing described | departs | Topic 1 |
| P-14 | runs and reproducibility | not enough detail to tell | Topic 5 |
| P-15 | each reflection shown | departs | C-05 |
| P-16 | full predicted pattern compared | departs | D-08 |
| P-17 | competing structures excluded | departs | D-03, D-07 |
| P-18 | α, θ independently fixed | departs | D-08 |
| P-19 | two techniques per phase | complies | Figs. 1–4; weakest for re-entrant DH, C-04 |

## Effect on verdicts

No verdict changed.

## Appendix: model script used for the recomputation

```python
import numpy as np
lam=12398.4/283.0; d0=38.6
def Ry(t): return np.array([[np.cos(t),0,np.sin(t)],[0,1,0],[-np.sin(t),0,np.cos(t)]])
def Rz(t): return np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]])
def Rx(t): return np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])
Fe=np.diag([1.,1.,-2.])
def arm(a,th,ph):
    R=Rz(ph)@Ry(th)@Rx(a); return R@Fe@R.T
def phis(j,eps,gam,C):
    C2,C3,C4=C
    return [4*j*eps+j*gam, C2+eps+4*j*eps-j*gam, C3+2*eps+4*j*eps+j*gam, C4+3*eps+4*j*eps-j*gam]
def amp(q,eps,gam,C,al,th,off,N=1500,hetero=False,pat=None):
    A=np.zeros((3,3),complex); base=[arm(al,th,0),arm(-al,th,0)]
    j=np.arange(N); w=np.hanning(N)
    for k in range(4):
        ph=np.array(phis(j,eps,gam,C)[k])*np.ones(N)
        s=(pat[k] if pat else (-1 if (hetero and k%2) else 1))
        M0=arm(s*al,th,0); M1=arm(-s*al,th,0)
        z=(4*j+k)*d0
        M=M0+M1*np.exp(1j*q*off)
        c,sn=np.cos(ph),np.sin(ph)
        R=np.zeros((N,3,3)); R[:,0,0]=c;R[:,0,1]=-sn;R[:,1,0]=sn;R[:,1,1]=c;R[:,2,2]=1
        T=np.einsum('nab,bc,ndc->nad',R,M,R)
        A+=np.einsum('n,nab->ab',w*np.exp(1j*q*z),T)
    return A/w.sum()
def inten(A,q,naz=24):
    Th=np.arcsin(q*lam/(4*np.pi))
    I=0
    for az in np.linspace(0,2*np.pi,naz,endpoint=False):
        B=Rz(az)@A@Rz(az).T
        inc=[np.array([0,1,0.]),np.array([np.sin(Th),0,np.cos(Th)])]
        out=[np.array([0,1,0.]),np.array([-np.sin(Th),0,np.cos(Th)])]
        I+=sum(abs(o@B@i)**2 for i in inc for o in out)
    return I/naz
def peaks(eps,gam):
    q4=2*np.pi/(4*d0); a=2*eps/np.pi; b=gam/(2*np.pi)
    return {'mm':q4*(1-a-b),'mp':q4*(1-a+b),'pm':q4*(1+a-b),'pp':q4*(1+a+b)}
def all4(eps=.62,gam=1.14,C=(0,np.pi,0),al=.08,th=np.radians(10),off=-d0/2,**kw):
    out={}
    for k,q in peaks(eps,gam).items():
        out[k]=max(inten(amp(q,eps,gam,C,al,th,off,**kw),q),1e-30)
    return out
def ratios(**kw):
    I=all4(**kw); return {k:I[k]/I['pp'] for k in ('mm','pm','mp')}
```
Ratios: `ratios()` returns Imm, Ipm, Imp over Ipp; `pat=[1,-1,1,-1]` gives adjacent-layer alternation and `C=(C2,C3,C4)` sets the constants.
