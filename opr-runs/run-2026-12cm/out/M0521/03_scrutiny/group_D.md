# Phase 3: Group D, Spin-dynamics calculations

### D-01: U fixed by bandwidths

**Claim (verbatim).** "The measured bandwidths of the FM and AFM magnon branches (∼11 and ∼3 meV) are best reproduced by the U = 9.5 eV couplings, which fixes U" (p.4)

**Internal evidence.** Only U = 9.5 eV spectra are shown, so "best" has no comparison. In Fig. 4c the traced lower branches reach about 5 meV (measured 3.1) and the highest traced points about 12 meV (measured 11). The energy scale behind the figure is inconsistent with Table I (D-03).

**Literature.** None.

**Alternatives.** Any coupling set rescaled to 11 meV.

**Standard practice.** Spectra or bandwidths at several U. (P-8, P-9, P-13)

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; p.4
- **Would settle it:** Calculated bandwidths versus U, with stated couplings.
- **Summary:** No other U is compared, and the energy scale is inconsistent with Table I.

### D-02: Isotropic model captures order and dynamics

**Claim (verbatim).** "the isotropic Heisenberg model captures both the fragile magnetic order and the spin dynamics of rouaite" (p.5)

**Internal evidence.** Qualitative agreement is good: two branch families, even-K minima, doubled periodicity, H dispersion (Fig. 4d), diffuse intensity. Quantitatively the broad feature is at about 6 versus 4 meV, moment and canting are too large, the 0.2 meV gap is absent by construction, and the calculated FM branch carries almost no visible weight where data show a clear branch.

**Literature.** The NMR study finds DM interactions important for the structure [C-009].

**Alternatives.** Anisotropic terms; different coupling values.

**Standard practice.** Point-by-point dispersion comparison is not made. (P-7, P-13)

**Strongest reading.** The model reproduces the qualitative structure of order and spectrum at a suitable energy scale.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p.4-5; C-009
- **Would settle it:** Overlay of calculated and measured peak positions with stated couplings.
- **Summary:** Qualitative agreement only; scale and several features disagree.

### D-03: Parameter-free agreement

**Claim (verbatim).** "The overall agreement, achieved with no adjustable parameters beyond the choice of U" (p.5)

**Internal evidence.** (1) Fig. 4 caption: 0.05 J1b ≃ 0.22 meV gives J1b = 4.4 meV (51 K); 0.0125 J1b ≃ 0.054 meV gives 4.3 meV. Table I has 23.1 K = 1.99 meV; Table S3 implies 42 K = 3.6 meV. The caption matches neither. (2) Reviewer bound: for Table I, harmonic one-magnon energies cannot exceed the largest per-site sum of |J| (S = 1/2, Gershgorin), 123 K = 10.6 meV on Cu2; Fig. 4c traces points to 12 meV. This is supporting only: DDMRG includes quantum renormalization and continua, and the Table S3 set would allow 15.8 meV. (3) Sec. S7 adjusts the energy scale to 11 meV for each λ of Fig. S8, including λ = 1; it does not say Fig. 4 was rescaled.

**Literature.** None needed.

**Alternatives.** Table I may simply be wrong and Fig. 4 computed directly from another DFT+U set, such as that behind Table S3; then nothing was tuned. The paper does not allow this to be checked.

**Standard practice.** State the couplings used to compute each figure (P-9). (P-8, P-9)

**Strongest reading.** The calculation may well be parameter-free, but the couplings it used cannot be identified, so this is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 4 caption; Table S3; Sec. S7
- **Would settle it:** Publish the exchange values entering DDMRG and any scale factor.
- **Summary:** The couplings behind the calculation do not match Table I, so parameter-free agreement cannot be checked.

### D-04: Two families of modes reproduced

**Claim (verbatim).** "the calculation reproduces the two qualitatively distinct sets of spin-wave modes observed by INS" (p.4)

**Internal evidence.** Fig. 4c has a low family and a high dispersive family with the stated periodicities (traced points). The high branch is nearly invisible in calculated intensity, and weight near its expected position forms a broad dome at 5-7 meV; the low family tops out higher than measured.

**Literature.** None.

**Alternatives.** Finite bond dimension and 4-wide cylinder smearing the upper branch.

**Standard practice.** Intensity comparison on the same colour scale. (P-13)

**Strongest reading.** The two families appear in the calculated peak positions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 2c
- **Would settle it:** Constant-Q cuts, data against calculation.
- **Summary:** Positions agree qualitatively; upper-branch intensity does not.

### D-05: Smaller interchain ratios

**Claim (verbatim).** "Reducing the couplings between neighboring chains relative to the dominant intrachain exchange improves the agreement in its characteristic energy after matching the overall bandwidth to experiment" (p.4; Sec. S7)

**Internal evidence.** Fig. S8a (λ = 0.5) places the diffuse maximum near 4.3 meV against about 5-6 at λ = 1. This rests on 9x4 clusters with rescaled energy; the ground state at λ = 0.5 is not reported, so whether the observed order survives is unknown.

**Literature.** None.

**Alternatives.** Finite-size shifts.

**Standard practice.** Check static order and cluster size at λ = 0.5. (P-13)

**Strongest reading.** In this small-cluster study a smaller λ lowers the diffuse feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S8
- **Summary:** The stated shift is visible in Fig. S8.

### D-06: Resemblance to 1D spinon continua

**Claim (verbatim).** "the overall structure of this spectrum — a dome at higher energy containing diffuse intensity which is perched atop magnon-band domes of roughly half the bandwidth which contain no diffuse intensity — closely resembles that of spinon continua observed in 1D spin chains" (p.4)

**Internal evidence.** Fig. 4c does show diffuse intensity near ξ = ±1 above lower branches whose interiors are dark, and Sec. S7 finds it weakens as interchain coupling rises. The resemblance is by eye; it is not seen as a dome around ξ = 0, and no convergence study (600 states, one broadening) is given.

**Literature.** Ref. [20] concerns an Ising-like XXZ chain (SrCo2V2O8) with confined spinons [C-004]; the two-spinon continuum it shows belongs to that model, not a frustrated multi-chain lattice.

**Alternatives.** Numerically broadened FM-branch weight; multi-magnon continuum, which DDMRG also contains.

**Standard practice.** Convergence study and comparison with the decoupled-chain limit. (P-13, P-6)

**Strongest reading.** The calculated spectrum qualitatively looks like a spinon continuum near ξ = ±1; the likeness does not by itself identify its origin, which is judged under C-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Sec. S6; C-004
- **Would settle it:** DDMRG versus λ → 0 and cluster size, with continuum weight tracked.
- **Summary:** A visible qualitative likeness near ξ = ±1, which alone does not identify spinons.

### D-07: Zone-boundary weight and anisotropy

**Claim (verbatim).** "while its enhancement in the experiment points to anisotropic interactions allowed by the P 21 symmetry" (p.5)

**Internal evidence.** No anisotropic calculation is shown. Different coupling values or form-factor and polarization factors could also change the weight.

**Literature.** None.

**Alternatives.** Coupling values; finite size (4x20 cluster).

**Standard practice.** Add the anisotropic term and recompute. (P-6)

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** Recalculation with a DM term.
- **Summary:** No calculation with anisotropy is shown.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
