# Group C

### C-01: New reflections at 10.9 GPa

**Check.** Fig. 2a changes visibly between 10.2 and 10.9 GPa, and Fig. 2c shows a volume step. The data are at room temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c
- **Summary:** New peaks and a volume discontinuity appear between 10.2 and 10.9 GPa.

### C-02: Identification as Pnma

**Claim (verbatim).** "the XRD patterns above 10.9 GPa could be fitted by the predicted Pnma phase (Figure 2b), apparently confirming the occurrence of phase transformation." (p. 5)

**Internal evidence.** Fig. 2b fits 10.9 GPa with P-3m1 plus Pnma, wRp 1.97 %, with a small difference curve. No other pressure above 10.9 GPa is shown fitted, and no refined parameters, phase fractions or goodness-of-fit beyond wRp are given. Pnma has many closely spaced reflection positions and the peaks are broad. The V/Z values for Pnma (Fig. 2c) imply fits at further pressures.

**Literature.** A low error index alone does not show a structural model is right [C-008].

**Alternatives.** Another low-symmetry cell could index the same broad peaks; the calculations searched two pressures and only Pnma is compared.

**Standard practice.** P-12: refined parameters at more than one pressure and a comparison with other candidates.

**Strongest reading.** A transition occurs, and Pnma is a plausible, calculation-backed assignment. This sentence hedges ("apparently"), but the abstract and Fig. 7 state Pnma outright.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3; C-008
- **Would settle it:** Refined cell and atomic parameters for Pnma at a single-phase pressure, with profile plots and alternative candidates.
- **Summary:** Pnma is consistent with the data and the calculations, but one two-phase fit is shown, with no lattice parameters, positions or competing model.

### C-03: Volume collapse of about 10 %

**Check.** V/Z falls monotonically in both phases; the step between 10.2 and 10.9 GPa is (142.2 − 127.9)/142.2 = 10.1 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Reading Fig. 2c gives (142.2 − 127.9)/142.2 = 10 %.

### C-04: Equation-of-state parameters

**Claim (verbatim).** "The fitted volume V0, bulk modulus B0 for P-3m1 phase is 161.9 ± 0.5 Å3, 92.9 ± 6.7 GPa, respectively; for Pnma phase, the corresponding value is 141.6 ± 1.7 Å3, 97.2 ± 13.3 GPa, respectively." (p. 5)

**Internal evidence.** V/Z read from Fig. 2c (±0.3 Å3) was put into the third-order Birch–Murnaghan formula. With B0′ = 4 the stated parameters give P = 4.6 GPa at the 3.9 GPa point and 15.8 GPa at the 10.2 GPa point (P-3m1), and 40.7 GPa at the 25.2 GPa point (Pnma). Fitting B0′ alone with V0, B0 fixed gives B0′ ≈ −1.2 (P-3m1) and 1.2 (Pnma), with rms 0.1 and 0.3 GPa. Fixing B0′ = 4 and refitting gives V0 ≈ 167 Å3, B0 ≈ 47 GPa (P-3m1) and 156 Å3, 37 GPa (Pnma).

**Literature.** No source is needed; this is arithmetic on the paper's own data.

**Alternatives.** B0′ may have floated to unphysically low values and been left out; or the values were quoted from another fit.

**Standard practice.** P-8: B0′ must be reported, and B0 is meaningless without it.

**Strongest reading.** The V(P) data are smooth; the quoted bulk moduli should not be used as material constants.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p. 5
- **Would settle it:** The B0′ values and fit inputs, or a refit with B0′ fixed at 4.
- **Summary:** With B0′ = 4 the stated V0 and B0 predict 15.8 GPa at the volume measured at 10.2 GPa; matching needs B0′ near −1, which is not reported.

### C-05: Pnma enthalpically favoured above about 5 GPa

**Check.** Fig. 3b gives ΔH ≈ +0.065 eV/atom at 0 GPa and −0.055 at 10 GPa; a linear crossing is near 5 GPa. Only two candidate structures are compared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The calculated difference changes sign between the 0 and 10 GPa points; the crossing is interpolated.

### C-06: Dynamical stability of Pnma

**Claim (verbatim).** "there are no imaginary values in the phonon spectra of the predicted structure Pnma after 10 GPa (Figure 3d,e), indicating its dynamical stability." (p. 4)

**Internal evidence.** Fig. 3d,e are 20 and 50 GPa and show no imaginary branches. Fig. 3c (0 GPa) does. Nothing between 0 and 20 GPa is shown.

**Literature.** No outside source needed.

**Alternatives.** An instability could persist to between 10 and 20 GPa.

**Standard practice.** A spectrum at the lowest pressure claimed is expected.

**Strongest reading.** Pnma is dynamically stable at 20 and 50 GPa in this calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c-e
- **Would settle it:** Phonon spectrum at 10 GPa.
- **Summary:** Stability is shown at 20 and 50 GPa; nothing between 0 and 20 GPa is shown, so stability just above 10 GPa is not.

### C-07: No structural transition in the first dome

**Check.** Fig. 2a shows the same peak set from 3.9 to 10.2 GPa. This excludes a transition at room temperature only, and says nothing about minor phases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Room-temperature XRD from 3.9 to 10.2 GPa is indexed by P-3m1.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
