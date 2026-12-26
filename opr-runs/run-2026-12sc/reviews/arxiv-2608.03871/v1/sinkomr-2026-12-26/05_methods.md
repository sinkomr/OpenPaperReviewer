# Phase 5: Methods deep-dive

## Topic 1: Is the reduced model, or the three-tone model, faithful to Eqs. (1)-(2)?

**What the paper does.** Expands one oscillator's field into three tones, quantizes each as an independent mode with its own dissipator (Eqs. 3-4), and treats the difference from the single-mode model as a quantum effect (pp.3-5).

**What standard practice requires.** Displace the strong drives into classical fields and keep the fluctuations of the one physical mode [C-001]; check a reduction against the unreduced equations.

**Assessment.** Gap. This review solved the unreduced problem.

*Calculation.* One oscillator, H/ħ = -Δ̄ a†a + K a†²a² + F cos(Ωt)(a + a†), Ω = 2π × 100 MHz, K/2π = -523 kHz, κ/2π = 324 kHz, nth = 0.01, F/2π = 175 MHz. This is Eqs. (1)-(2) in the midpoint frame after the rotating-wave approximation. The linear driven response α(t) is displaced out (exact change of variables), ρ is expanded in Fourier harmonics |k| ≤ 3, and the Liouvillian is solved directly. The photon number of the displaced field, averaged over a period, is compared with the paper's midpoint photon number (it includes all non-pump photons, so it is an upper bound on the midpoint part). Cutoffs 28 and 32 Fock states (|k| ≤ 3 and 4) agree to within 0.06 photons on the points tested.

*Independent repeat (Phase 7).* A second solver used no displacement and no harmonic truncation: the full time-dependent master equation in a 30-state Fock basis, integrated over one drive period (RK4) to build the period propagator, whose fixed point is the stationary state. The midpoint number is the period-averaged ⟨a†a⟩ minus the squared coherent amplitudes at ±100 MHz. It gave 4.42, 4.75, 4.21, 2.30 at -7.26, -6.7, -6, -4 MHz and weak-probe minima at -3.50 (Δ̄ = -12), -2.95 (-2) and -3.00 MHz (0).

| Δ̄/2π (MHz) | -10 | -9 | -8 | -7.26 | -6.7 | -6 | -4 | -2 |
|---|---|---|---|---|---|---|---|---|
| exact, κD[a] only (both solvers) | 0.38 | 2.2 | 4.8 | 4.42 | 4.75 | 4.21 | 2.30 | 0.46 |
| single-mode reduction, κD[a] only (computed here) | 0.44 | 2.54 | 4.95 | 4.52 | 4.77 | 4.22 | 2.30 | 0.46 |
| paper, quantum single-mode, with two-photon loss κ/10 (stored array) | 0.19 | 0.95 | 3.35 | 4.11 | 4.53 | 4.13 | 2.29 | 0.46 |
| paper, quantum three-mode (stored array) | 1.67 | 1.63 | 2.03 | 1.88 | 2.02 | 2.08 | 0.42 | 0.09 |

The like-for-like comparison is between the first two rows. Where a two-photon loss κ/10 is added to the exact model, the result depends on which field it acts on: on the displaced (fluctuation) field it gives 4.10, 4.56, 4.16, 2.30 at the four points above; on the whole field a, where the pump amplitude turns part of it into extra single-photon damping, 3.54, 4.19, 3.99, 2.25. Both stay far from the three-mode values.

Weak-probe response of the same exact model (minimum of |S21|): -3.50 MHz at Δ̄ = -12 MHz, -2.95 to -3.00 MHz at Δ̄ = -2 to 0 MHz. Measured: about -7.1 to -7.6 MHz.

![Measured spectrum and model photon numbers](figures/fig_model_check.png)

*(a) Fig. 2(c) redrawn from the authors' raw array (Zenodo 10.5281/zenodo.21792957, CC BY 4.0), with a line added at the pump-only shift for F = 175 MHz. (b) The stored curves of Fig. 4(b) with this review's exact solution of Eqs. (1)-(2), κD[a] only, added; the single-mode curve includes two-photon loss.*

*Why the three-mode model differs (interpretation).* There is one oscillator and one commutator [a, a†] = 1. Three independent bosons add two extra vacua. The process that turns two midpoint photons into one photon in each pump mode is energy-conserving in that model, so the pump modes fill: stored n1, n2 reach 1.3-1.7, against |α|² ≈ 0.77 for the coherent drive. Those extra photons supply the extra shift and drain the midpoint mode. In the single oscillator, emission at ±100 MHz from resonance is suppressed by the resonator's own response. This would be falsified by a direct solution of Eqs. (1)-(2) showing pump-frequency emission of that size.

*Core of the solver used* (NumPy/SciPy), so the calculation can be repeated:

```python
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu
K, kap, ke, Om = -0.523, 0.324, 0.275, 100.0
def model(delta,F,N,km=3,nth=0.01,kap2=0.0):
    a=sp.diags(np.sqrt(np.arange(1,N)),1,format="csr"); ad=a.T.tocsr(); I=sp.identity(N,format="csr")
    al={+1:(F/2)/(-Om+delta+0.5j*kap), -1:(F/2)/(Om+delta+0.5j*kap)}
    def mul(x,y):
        z={}
        for i,u in x.items():
            for j,v in y.items(): z[i+j]=z.get(i+j,0)+u*v
        return z
    conj={-m:np.conj(v) for m,v in al.items()}
    al2=mul(al,al); abs2=mul(conj,al); cub=mul(abs2,al)
    H={}
    def add(m,op): H[m]=H.get(m,0)+op
    add(0,-delta*(ad@a)+K*(ad@ad@a@a))
    for m,v in al.items():
        add(m, 2*K*v*(ad@ad@a)); add(-m, 2*K*np.conj(v)*(ad@a@a))
    for m,v in al2.items():
        add(m, K*v*(ad@ad)); add(-m, K*np.conj(v)*(a@a))
    for m,v in abs2.items(): add(m, 4*K*v*(ad@a))
    for m,v in cub.items():
        add(m, 2*K*v*ad); add(-m, 2*K*np.conj(v)*a)
    com=lambda h:-1j*(sp.kron(I,h)-sp.kron(h.T,I))
    L={m:com(h) for m,h in H.items()}
    for c in (np.sqrt(kap*(nth+1))*a, np.sqrt(kap*nth)*ad, np.sqrt(kap2*(nth+1))*a@a):
        cc=c.T@c
        L[0]=L[0]+sp.kron(c,c)-0.5*sp.kron(I,cc)-0.5*sp.kron(cc.T,I)
    return a,ad,I,L,al
def floq(L,N,km,nu=0.0):
    n=2*km+1; d=N*N
    A=sum(sp.kron(sp.diags(np.ones(n-abs(m)),-m,shape=(n,n)),Lm) for m,Lm in L.items() if abs(m)<n)
    return (A-sp.kron(sp.diags(1j*(np.arange(-km,km+1)*Om-nu)),sp.identity(d))).tocsr()
def steady(delta,F,N,km=3,**kw):
    a,ad,I,L,al=model(delta,F,N,km,**kw)
    A=floq(L,N,km).tolil(); d=N*N; row=km*d
    A[row,:]=0; A[row,row+np.arange(N)*(N+1)]=1
    rhs=np.zeros(A.shape[0],complex); rhs[row]=1
    x=splu(A.tocsc()).solve(rhs).reshape(2*km+1,d)
    rho=[x[i].reshape(N,N,order="F") for i in range(2*km+1)]
    nb=np.real((ad@a@rho[km]).trace()); b=(a@rho[km]).trace()
    return nb,b,rho,L,al,a,ad,I
def s21(delta,F,N,dps,km=2,**kw):
    nb,b,rho,L,al,a,ad,I=steady(delta,F,N,km,**kw); d=N*N
    C=-1j*(sp.kron(I,ad)-sp.kron(ad.T,I))
    rhs=np.concatenate([-(C@r.flatten(order="F")) for r in rho])
    out=[]
    for dp in dps:
        x=splu(floq(L,N,km,dp-delta).tocsc()).solve(rhs).reshape(2*km+1,d)
        out.append(1-ke/2*(1j*(a@x[km].reshape(N,N,order="F")).trace()))
    return np.array(out),nb
```

**Claims affected.** D-02, D-03, D-04, D-05, D-06, D-09, C-01.

**What would close it.** A direct solution of Eqs. (1)-(2) by the authors, including S21.

## Topic 2: Undisclosed terms in the numerics

**What the paper does.** States κD[a] and Eqs. (3)-(4) (pp.2-3).

**What standard practice requires.** The simulated Hamiltonian and dissipators are those stated.

**Assessment.** Gap. (i) The shipped three-mode scripts (code/mesolve/*.jl) use -(Δ - 2K) a†a for every mode, a shift of about 1.05 MHz absent from Eqs. (1)-(4). A steady-state solve of the three-mode model by this review (displaced pump modes with 4 Fock states each, 12 for the midpoint mode) gives n3 = 0.43 with the term and 0.86 without it at -4 MHz (stored 0.42), and n1, n2, n3 = 1.14, 1.11, 2.07 with it at -6 MHz (stored 1.15, 1.11, 2.08; without it n1, n2 = 1.37, 1.36). Because the term shifts all three detunings equally, the stored curve at Δ̄ is the stated model's curve at Δ̄ + 1.05 MHz: with the paper's equations the curve would lie about 1.05 MHz toward zero detuning. At -12 MHz a first solve with 3 pump states agreed poorly (1.25 against 0.41), probably from the small cutoff, and at -7.26 MHz a cutoff of 4 is not yet converged (2.08 against 1.88). The script in the archive also has drive 200 MHz and a doubled rate, so it is not exactly the one that made the stored data. (ii) The single-mode runs add two-photon loss κ/10 and nth = 0.01 (nth also in the three-mode runs). (iii) The truncated-Wigner detuning shift +6K is the correct symmetric-ordering term and is not an error.

**Claims affected.** A-03, C-03, D-04.

**What would close it.** State the simulated Hamiltonian and dissipators, and regenerate Fig. 4 without the extra term.

## Topic 3: Drive-amplitude calibration

**What the paper does.** Quotes generator powers (Fig. 2) and uses F/2π = 175 MHz (Fig. 3); the link is not given.

**What standard practice requires.** An in-situ photon-number calibration, commonly from the ac Stark shift [C-005].

**Assessment.** Gap. The attenuation function in the plotting notebook contains a different device frequency and inconsistent units, and does not by itself give 175 MHz. Cross-check from the authors' data: the midpoint resonance in the Fig. 2(b) setting is shifted by 0.40 ± 0.10 MHz (dips at -0.25 to -0.27 MHz for Δ̄ = ±3 MHz, unpumped +0.13 MHz). A pump shift ∝ P/Δ12² scales by 10^(20/10) × (80/200)² = 16, giving 6.4 ± 1.6 MHz for Fig. 2(c); measured 7.3 MHz; the model value is 3.2 MHz. Assumptions: equal line transmission at ±40 and ±100 MHz, linear generator over 20 dB. A shift of 7.3 MHz needs |α|² ≈ 1.75 per tone, F ≈ 265 MHz.

The exact one-oscillator model at F = 265 MHz puts the weak-probe resonance near -6.7 MHz at Δ̄ = 0, close to the measured position.

With equal tones the pair drive is half the pump shift (Geff = 4Kα1α2), 3.7 MHz at that F. The data show a resonance that stays flat within about 0.2 MHz from Δ̄ = -6 to -2 MHz and a window only about 2.4 MHz wide, which suggests an effective pair drive near 1 MHz (an estimate from the two-level Bogoliubov frequencies, not a fit). No model in the paper has this, and this review did not find one.

**Claims affected.** D-01, C-04, B-06.

**What would close it.** Single-tone Stark calibration for each pump frequency.

## Topic 4: Spectroscopy, controls and uncertainties

**What the paper does.** Fig. 2 at three powers.

**What standard practice requires.** Power dependence, a reference without the effect, parameter uncertainties.

**Assessment.** Sound in part: the low-power panel serves as a control and the window is clear in raw data. Gap: no uncertainties on ω0, K, κe, κi or the shifts; one device; no power sweep of the window edges.

**Claims affected.** A-02, B-06.

**What would close it.** Fits with uncertainties; window edges against power.

## Topic 5: Availability

**What the paper does.** Zenodo archive with data, notebooks and scripts.

**Assessment.** Sound for data and code, which made this check possible. Gap: the Supplemental Material [40] is not available.

**Claims affected.** A-02, C-05, D-08.

**What would close it.** Post the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | complies; supplement missing | Topic 5 |
| P-2 | uncertainties | departs | Topic 4 |
| P-3 | drive calibration described | departs | Topic 3 |
| P-4 | off condition | complies | B-02 |
| P-5 | alternatives tested | departs | D-01, D-02 |
| P-6 | processing described | not enough detail to tell (raw dB plotted) | Topic 4 |
| P-7 | evidence proportional | departs | D-03, D-09 |
| P-8 | abstract matches results | departs | D-03, D-10, E-03 |
| P-9 | values consistent | departs | A-03, C-04, Topic 2 |
| P-10 | figures show what is said | departs in part | C-04 |
| P-11 | replication | departs (one device) | Topic 4 |
| P-12 | in-situ calibration | departs | Topic 3 |
| P-13 | reduction against unreduced equations | departs | Topic 1 |
| P-14 | cutoffs and dissipators | departs | Topic 2 |
| P-15 | TWA validity | departs | D-05 |

## Effect on verdicts

The calculations above were made before the Phase 3 verdicts were written. Phase 7 repeated the central one by a second route and changed D-03 (Contradicted to Unsupported), C-04 (Major to Minor) and E-03 (to Supported); see 07_verification.md.
