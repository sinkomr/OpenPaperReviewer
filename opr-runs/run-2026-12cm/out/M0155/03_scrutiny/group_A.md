# Phase 3: Group A, design and theory

### A-01: Bulk winding vanishes

**Check.** Re q = v is constant and non-zero over k, so the path cannot enclose the origin; the winding is zero for either sign of v. The symbol follows from Eq. (1) by direct Fourier transform.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Eq. (1)
- **Summary:** Follows directly from the symbol.

### A-02: Trivial bulk, paired opposite-chirality modes

**Claim (verbatim).** "Our acoustic chains are trivial under the bulk–boundary correspondence (Fig. 1A), with vanishing bulk winding numbers and no end modes, yet host mid-gap modes of opposite chirality that coincide in real space and are separated only in phase space" (p. 3; abstract)

**Internal evidence.** Fig. 2F,G and the deposited spectra show only 2 (Case 1) and 4 (Case 2) eigenvalues inside the gap (tight binding: ±0.005 against ±2.10; ±0.011, ±0.014 against ±0.90). Mode intensities sit at the coupling zeros, not at the ends.

**Literature.** The construction matches examples already in the cited theory: ref. 43, Eq. (51), has four zero modes whose chiralities only mixed x-k windings detect [C-001]; ref. 53, Sec. V B, treats a zero-hopping Kitaev chain with two Jackiw-Rebbi modes at k = 0 and π whose global winding cancels [C-003]. The paper cites both works for the framework but does not say that its chains realise these examples.

**Alternatives.** Ordinary description: a two-valley Dirac mass kink at each sign change of v. It is the same physics and does not contradict the claim.

**Standard practice.** The protection needs smooth textures. A sublattice-preserving short-range bond disorder of 0.2 w in the tight-binding model (500 draws, reviewer calculation) raises the near-zero to first-bulk ratio to a median 0.11 (95th percentile about 0.3).

**Strongest reading.** As written, for the designed model and its full-wave simulation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001; C-003
- **Summary:** Spectra and symbol establish it for the design; the model has close precedents in refs. 43 and 53.

### A-03: Near-zero spectra

**Check.** The deposited eigenvalue tables give full-wave near-zero pairs averaging 2296.77 Hz (Case 1) and the four Case 2 values averaging 2299.3 Hz, matching the text [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2F,G; C-013
- **Summary:** Reproduced from the deposited spectra.

### A-04: Coupling design

**Check.** Inverting the deposited full-wave response matrices gives intracell and intercell couplings that match the designed profile up to one overall scale with a relative error of 3 % for both chains (reviewer analysis of C-013). The calibration method follows ref. 50 [C-006]. This is a check of the simulated geometry; the printed sample is addressed under B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C; C-013; C-006
- **Summary:** Simulated geometry reproduces the designed couplings to 3 %.

### A-05: Theoretical shell windings

**Check.** Linearising q = v'(x−x0)x + 2iw k cos(k0) with v' < 0 gives a clockwise image of a counterclockwise contour at k0 = 0 (winding −1) and the reverse at π (+1). Case 2 flips both at the second zero because v' changes sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Summary:** Signs follow from linearising the symbol.

### A-06: One zero mode per point

**Check.** Each linearised point is a Jackiw-Rebbi problem with one normalisable solution on the sublattice fixed by the sign of the mass slope [C-001]. Note 1 was not available; the result is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 5-6; C-001
- **Summary:** Standard Jackiw-Rebbi result.

### A-07: Finite-size convergence

**Check.** The deposited table gives 1 − |trace| = 0.055, 0.0041, 3.7e-5, 4.7e-9 (Case 1) and 0.19, 0.033, 9.6e-4, 9.0e-7 (Case 2) for N = 15, 30, 60, 120 [C-013]; the logarithm falls roughly linearly in N (Case 1 slopes −0.17, −0.16, −0.15 per cell). The reviewer reproduced only the N = 15 values (−0.945, −0.806).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-013
- **Summary:** Deposited values decay exponentially; only N = 15 recomputed.

### A-08: Cancellation in real space

**Check.** Net chirality at each position is −1 + 1 = 0, and the defect index (difference of bulk windings) is zero [C-005]. The momentum-resolved windings are ±1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6; C-005
- **Summary:** Consistent with A-01 and A-05.

### A-09: Statement of the correspondence

**Check.** Refs. 43 and 44 state this equality (I_M = I_S) [C-001] [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-002
- **Summary:** The cited theory states it.

## Group A summary

- Verdicts: 9 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-05
- Registry changes made in this phase: none
