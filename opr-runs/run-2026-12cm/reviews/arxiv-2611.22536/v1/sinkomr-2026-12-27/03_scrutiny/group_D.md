# Phase 3: Group D, Model

### D-01: Mean-field gap closes at 104 K

**Claim (verbatim).** "the single-particle gap |Δ(𝑇)| gradually decreases with increasing temperature and vanishes at 𝑇𝑔 = 104 K" (p.4, Fig. 3b)

**Internal evidence.** Fig. 3b: 19.0 meV falls to zero at 104 K, so 2Delta0/(kB Tg) = 4.24. The input 2|Delta| = 38 meV is called experimentally estimated from Fig. SV(c), but no criterion, fit or uncertainty is given and no feature at ±19 mV can be identified there: the 10 K curve is a broad dip with slopes out to about ±50 mV or more. The momentum cutoff of the gap equation, on which g depends, is not stated. Tg scales nearly in proportion to the input gap.

**Literature.** The companion quotes a partial gap within ±50 mV [C-001]; STM on films gives 67 and 140 meV [C-002, C-003]. The finite-q construction follows [38] [C-004].

**Alternatives.** With a gap chosen from the broad feature (2|Delta| near 100 meV) the same ratio would put Tg near 270 K.

**Standard practice.** State how the gap was extracted, its range, and the resulting range of Tg (P-2, P-15).

**Strongest reading.** Given 38 meV, the chosen parabolic-band model closes near 104 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. SV(c); paper: SV; C-001
- **Would settle it:** A documented gap extraction with uncertainty, propagated to Tg.
- **Summary:** Agreement with 100 K depends on an input whose extraction is not shown.

### D-02: Density-wave order vanishes at 84 K from phase fluctuations

**Claim (verbatim).** "causing the phason excitation gap 𝑚 𝜃 (𝑇) to collapse and the coherent densitywave order to vanish abruptly at approximately 84 K" (p.4, Fig. 3d)

**Internal evidence.** Eqs. (4), (8) and the Fig. 3 caption give rho_Q proportional to |Delta| exp(-x/2) and phason gap m = m0 exp(-l^2 x/4), with x = <dtheta^2>, l = 5. So rho_Q/rho_Q(0) = (Delta/Delta0)(m/m0)^(2/25). Fig. SVIII (Delta and rho_Q on one axis) and Fig. 3c (m): at 80 K Delta/Delta0 = 0.69 and m/m0 = 0.83, giving 0.68; plotted 0.57 (0.59 in Fig. 3d). At 82-83 K the formula gives 0.63-0.65; plotted 0.45-0.50. Reading uncertainty about ±0.02. The plotted rho_Q is close to Delta/Delta0 times m/m0 from 50 to 80 K, which is not the stated formula. The temperature dependence of D in Eq. (S55) cannot account for it, since it enters only as a 1/25 power.

**What does not depend on this.** The abrupt loss of order near 84 K comes from the self-consistent loop of Eqs. (8), (9) losing its solution (Fig. 3c; SI Eq. S13), not from the plotted values of rho_Q. The claim as worded therefore stands as a model result; the curve drawn for it, and the size of the suppression below the jump, do not.

**Literature.** Not needed.

**Alternatives.** A different definition of rho_Q in the code, a different fluctuation entering Figs. 3c and 3d, or a factor in the exponent. The paper states none.

**Standard practice.** Plotted model output follows the stated equations (P-4, P-5).

**Strongest reading.** The model loses order discontinuously near 84 K. With the stated equations rho_Q would stay near 0.6 just below the jump, and continuous suppression by phase fluctuations would be only a few percent; the rho_Q^4 comparison with the Raman intensity (C-03) then fits worse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3c, 3d; paper: Fig. SVIII; paper: Eqs. (4), (8)
- **Would settle it:** Tabulated x(T), Delta(T) and rho_Q(T), or the code.
- **Summary:** The model jump near 84 K stands; the plotted rho_Q curve does not follow the stated equations.

### D-03: Phason softening drives decoherence above Tc

**Claim (verbatim).** "heating-induced gap softening enhances phase fluctuations and drives condensate phase decoherence above 𝑇𝑐" (Abstract)

**Internal evidence.** The mechanism is the runaway of a self-consistent harmonic loop, m^2 = m0^2 exp(-l^2 x/2) with x from a Bose integral. It is a model result. Experimentally only a 5% softening up to 70 K is seen; no gapless phason or diverging variance is measured. D and f are not tabulated. Reviewer check (assumption-laden): with D taken as a density of states of 0.072 eV^-1 Å^-2 (both valleys and spins, upper estimate) and velocities read from Fig. 3c inset II at each temperature, the loop loses its solution near 57-59 K; with the low-temperature velocities held fixed it reaches 84 K; matching the plotted gap from 50 to 80 K would need D of about 0.5 to 1 eV^-1 Å^-2. The estimate is too sensitive to decide whether Tc = 84 K follows; it shows that D and f_ij are needed.

**Literature.** For a 2D phase field with p-fold anisotropy, renormalization-group work finds that sixfold fields become irrelevant below the isotropic transition [C-006], and for five states numerics study two transitions with an intermediate massless phase [C-007]. A Gaussian variational loop gives a single first-order jump and cannot describe such a regime.

**Alternatives.** Loss of order by amplitude suppression (the model's own Delta already falls 31% by 80 K); disorder-driven domains; defect (dislocation) unbinding.

**Standard practice.** Report stiffnesses; discuss limits of the harmonic approximation and of 2D vortices (P-17).

**Strongest reading.** Within the harmonic approximation and unreported stiffnesses, pinning-gap renormalization can end long-range order below the mean-field gap temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (4)-(9); paper: Figs. 3c, 3d; C-006; C-007
- **Would settle it:** Stiffness values and a treatment that includes vortices, for example a five-state clock or XY simulation with the computed couplings.
- **Summary:** A possible model mechanism, not an established cause.

### D-04: Calculation quantitatively captures the observations

**Claim (verbatim).** "The self-consistent microscopic calculation quantitatively captures our key observations" (Abstract)

**Internal evidence.** Matches shown: Tg 104 against about 100 K, Tc 84 against about 80 K, the M1 softening, the intensity trend, and Q = 0.352 against 0.362 Å^-1. Inputs set from data: the gap (38 meV) and pinning (50 cm^-1); mu and masses from DFT fits. Unreported: D, f, cutoff. The intensity uses a phenomenological law. The plotted rho_Q departs from the stated equations (D-02).

**Literature.** Not applicable.

**Alternatives.** Agreement in Tg follows largely from the chosen gap (D-01); any order parameter closing near 80 K fits the intensity comparably (C-03).

**Standard practice.** Parameter sensitivity and code (P-2, P-4).

**Strongest reading.** With two inputs taken from experiment, the model can give temperatures close to those seen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SV; paper: Figs. 3b-d
- **Would settle it:** A sensitivity table of Tg and Tc against gap, pinning, mu and cutoff, with code.
- **Summary:** Partly fitted, incompletely specified, and internally inconsistent in one plot.

### D-05: Excitonic nematicity

**Check.** Fig. 3c inset II: c_y/c_x about 2.4 at low T in a model with isotropic parabolic bands and q along y. This anisotropy is put in by restricting q parallel to Qe (SV); the real 1T' lattice already has no rotational symmetry to break, so calling it emergent nematicity of the material does not follow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SV; paper: Fig. 3c
- **Would settle it:** Restate as model stiffness anisotropy.
- **Summary:** Model stiffness is anisotropic; no spontaneous nematicity of the crystal is implied.

### D-06: Calculated wave vector close to measured

**Check.** 0.3020 + 0.0497 = 0.3517 Å^-1 against 2pi/(5 x 3.468) = 0.3623 Å^-1, 3% apart, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic and comparison hold.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
