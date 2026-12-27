# Group C: Continuum model and topology

### C-01: Origin of X_II, X_III

**Claim (verbatim).** "the two higher-energy ones (X II , X III ) originate from the finite-momentum excitons hybridized with the zero-momentum state via moiré Umklapp scattering [25]." (p. 2)

**Check.** Wu et al. [C-001] propose moiré satellite excitons in MoS2/WS2 theory. Naik et al. [C-002] assign peak III of WSe2/WS2 to an intralayer charge-transfer exciton and state that the continuum model is intrinsically unable to predict it. The paper uses both pictures (p. 2 and p. 6) without reconciling them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Compare the model with a calculation that includes electron-hole relative motion under pressure.
- **Summary:** This is the continuum-model picture; the paper's own source [26] finds X_III is charge-transfer and outside that picture.

### C-02: Potential modulation captured by model

**Claim (verbatim).** "which reveal drastic modulation of the excitonic moiré-potential landscape captured by a continuum model" (Abstract, p. 1)

**Check.** Reproduced independently (NumPy, Topic 2): at the paper's (V, Ψ) the peak positions match Fig. S8 within 1 meV and A_IV/A_I, A_III/A_I match Fig. 2d. The representative peak-to-peak potential goes from 299 meV (0.5 GPa) to 487 meV (3.0 GPa). Agreement is within a 30% tolerance by construction; with 10% tolerance the reviewer finds no solution at 0.0, 2.3, 3.0 and 3.6 GPa. A check the fit did not use: the predicted X_I shift from 0.5 to 3.0 GPa is −82 meV plus the 20° blueshift of about +20 meV, −62 meV against −65 observed; at 3.6 GPa about −59 against −84. Naik et al. [C-002] state the continuum model cannot describe the charge-transfer peak III. Alternatives (change in J, strain, reconstruction, disorder broadening) are addressed only for J and M (Fig. S20). In the reviewer's 30% regions, any single V from 28 to 48 meV (Ψ rising alone), or any single Ψ from 19.5° to 35.5° (V rising alone), fits every compression pressure; with V held fixed the peak-to-peak amplitude need not grow. Strongest reply: two parameters reproduce the trends and the X_I shift to 3.0 GPa; the text also says DFT is needed. Established: within this model, the potential must change with pressure toward stronger confinement; its size and form are not fixed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, S9; C-002
- **Would settle it:** A pressure-dependent first-principles exciton calculation, or a fit that uses absolute energies and line shapes with stated parameter uncertainties.
- **Summary:** A two-parameter effective model follows the trends, but its parameters are weakly constrained and it cannot represent the charge-transfer state the paper assigns to X_III.

### C-03: Theory agrees with experiment

**Claim (verbatim).** "show good agreement with experiment in both the spectral weight ratios and energy separations" (p. 4)

**Check.** Read from Fig. 2d and recomputed: E_III−E_I 75 (theory) against 96 meV at 0.0 GPa and 80 against 92 at 0.5 GPa; A_III/A_I 1.11 against 1.50 at 3.0 GPa. These are the quantities used to choose (V, Ψ) with 30% tolerance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Report residuals and compare with quantities not fitted.
- **Summary:** Trends agree; individual values differ by up to about 25%, and the compared quantities are the fit constraints.

### C-04: V and Ψ both increase

**Claim (verbatim).** "The agreement between the simulation and experiment reveals a pressure-induced increase in both 𝑉𝑉 and 𝛹𝛹 of the excitonic moiré potential" (p. 4)

**Check.** Fig. S9h: V* = 34, 29, 36, 32, 34, 42, 47, 47 meV and Ψ* = 11.5, 22.5, 21.5, 26, 27.5, 29, 34, 34.5° at 0.0, 0.5, 0.6, 1.2, 1.8, 2.3, 3.0, 3.6 GPa. On compression (0.5 to 3.6 GPa) both centres rise monotonically. The 0.0 and 0.6 GPa values (decompression) exceed the 0.5 GPa V*, and 0.6 differs from 0.5 by 7 meV, more than the change from 0.5 to 1.8 GPa (5 meV). Fig. 2e shows only four pressures, all compression. Reviewer's recomputation of the 30% regions: V 18-48 meV, Ψ 15.5-36° at 0.5 GPa; V 28-79 meV, Ψ 18.5-60° at 3.0 GPa. The bands move outward, so some combination of V and Ψ rises; the two are not separately determined: a constant V (28-48 meV) with only Ψ rising, or a constant Ψ (19.5-35.5°) with only V rising, stays inside every compression region. Strongest reply: the compression centres (Fig. 2e) rise in both. That is a choice of centre within each region, not a measured increase in each. Established: the allowed band moves to larger V and Ψ from 0.5 to 3.6 GPa on compression.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9h, Fig. 2e
- **Would settle it:** Fit with a continuous cost function and quoted confidence regions for every pressure, including decompression.
- **Summary:** The chosen centres rise on compression, but either V or Ψ alone could be constant within the 30% regions, and decompression centres break the V* trend.

### C-05: Deeper and steeper potential

**Check.** With Δ = 2V Σ cos(b·r − Ψ): minimum 6V cos(Ψ+120°) = −138 meV at (29, 22.5) and −254 meV at (47, 34); curvature scales with that depth. In the normalised inset the minima coincide closely, so the steepening is mainly amplitude. It holds for the chosen centres and inherits the uncertainty of C-04: at constant V = 34 meV, raising only Ψ deepens the minimum but does not raise the peak-to-peak amplitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the chosen parameters: peak-to-peak rises 299 to 487 meV and curvature at the minimum about 1.8 times.

### C-06: Feasible topological transition

**Claim (verbatim).** "More importantly, the pressure evolution suggests a feasible means of realizing a topological transition of the exciton band." (p. 4)

**Check.** Reproduced: the |C|=1 boundary of Fig. S10 is recovered (Ψ = 25.4° at V = 29 meV). 92% of the 30% region at 0.5 GPa and none at 1.2 GPa has |C|=1. But the 0.6 GPa representative point (36, 21.5) already has C=0. J matters: at 33.6 (16% lower, the size of change the paper estimates at 3.6 GPa, p. 17) the 0.5 GPa point is C=0 and no compression point has |C|=1; at 48 (20% higher) the transition lies between 1.2 and 1.8 GPa. With h_z = 0.5 meV it lies between 2.3 and 3.0 GPa. J = 0.04 eV·nm is taken from [25], where it was derived for MoS2 [C-001]; the paper's sensitivity test (Fig. S20) looks at spectra only. No magnetic-field, edge or Berry-curvature measurement is made. Strongest reply: the text says only "suggests" and calls for DFT (p. 4), and in every variant tried a boundary still lies between the 0.0 and 3.0 GPa centres. But that caveat concerns the potential and excitons, not J or h_z, and the low-pressure side then rests on a decompression point. Established: in the model, a transition is possible at a pressure that is not fixed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S9h, Fig. S10, SM 5; C-001
- **Would settle it:** Chern map with its uncertainty from J, M and h_z, then a field-dependent measurement sensitive to exciton-band topology.
- **Summary:** The model at its chosen J and h_z puts a transition between 0.5 and 1.2 GPa, but its pressure depends strongly on J and h_z, and nothing topological is measured.

### C-07: Zeeman value

**Claim (verbatim).** "using a fixed Zeeman splitting of 1.5 meV accessible experimentally [2]" (p. 4)

**Check.** Reviewer's recomputation with H + h_z τ_z, h_z = 1.5 meV (the convention of [25]) gives boundary Ψ = 33.3, 19.0, 12.0, 5.9° at V = 20, 40, 60, 100 meV, matching Fig. S10a. The captions differ: Fig. 2 says "Zeeman field", Fig. S10 "splitting (h_z = 1.5 meV)". With h_z = 0.75 (splitting 1.5 meV) it gives 43.7, 28.5, 19.2, 10.2°, which does not match, and the transition would lie between 1.8 and 2.3 GPa. With the neutral-filling exciton g-factor of about −4 [C-003], 3 meV needs about 13 T (1.5 meV about 6.5 T); [C-003] shows data to 8 T. The conclusion that some field gives a transition survives.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10, SM 5; C-001; C-003
- **Would settle it:** State the Zeeman term in the Hamiltonian and the field it corresponds to.
- **Summary:** The plotted boundary is reproduced only with ±1.5 meV per valley, a 3 meV splitting.

### C-08: Two Chern regions

**Check.** Fukui lattice method on the lowest band gives |C| = 1 and 0 on either side of the plotted boundary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently; the sign depends on convention.

### C-09: J and M insensitivity

**Check.** Fig. S20 shows peak shifts of a few meV. Effect of J on topology is judged under C-06. M = 1 m0 is used; [25] used 1.3 m0 for MoS2, which the reviewer finds does not change the Chern assignments of the representative points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True for the spectra; it does not extend to the Chern boundary (see C-06).

### C-10: X_IV as cluster

**Check.** The model gives the cluster and its growth, reproduced by the reviewer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The model gives the cluster and its growth, reproduced by the reviewer.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
