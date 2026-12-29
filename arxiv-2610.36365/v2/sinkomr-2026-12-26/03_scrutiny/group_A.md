# Phase 3, Group A: Model and foundations

### A-01: paths included in the model

**Check.** Fig. 2, Eqs. 1-8 and Eqs. B3-B8 contain the direct Q1-Q2 capacitance, a drive-to-coupler capacitance and drive-to-victim capacitances for each line. The reviewer's independent implementation of these equations (checks/model.py.txt) reproduces the Table I curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The listed paths are all present in the circuit and equations.

### A-02: coherent sum and interference

**Check.** Eq. 17 follows from diagonalising the driven linear three-mode problem (Apps. D, E). The reviewer's direct solution of the same linear response gives nulls at 3.94 GHz (XY1) and 4.07 GHz (XY2) with Table I values, matching the solid curves of Fig. 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently, including both null positions.

### A-03: induced drive without direct stray capacitance

**Check.** Eq. B25 follows from eliminating the common modes; the induced terms survive when the direct capacitances are zero. The same channel was reported earlier for floating transmons [C-001], which the paper does not cite (a citation point, not a verdict point; P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. B25 and agrees with earlier uncited work.

### A-04: analytic against numerical cross-Rabi

**Claim (verbatim).** "The analytical and numerical results show very good agreement over the full coupler-frequency range." (App. K)

**Internal evidence.** Fig. 15(b) agrees closely. In Fig. 15(a) the numerical points lie above the analytic line across the range from 0.6 to about 3.5 GHz by about 10 to 13 % (near 0.6 GHz about 4.8 against 4.4 MHz; reading uncertainty a few per cent), against a comparison quoted with no number.

**Literature.** Not needed.

**Alternatives.** The gap may come from the first-order truncation, or from a numerical resonance or calibration convention; the paper does not say (P-11).

**Standard practice.** A residual panel or a stated maximum deviation would be normal.

**Strongest reading.** Agreement is close for XY2; for XY1 the two differ by about 10 to 13 % over most of the range below the dip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 15(a)
- **Would settle it:** the numerical and analytic values in a table, with their fractional difference.
- **Summary:** For XY1 the numerics exceed the analytic curve by about 10–13 % from 0.6 to 3.5 GHz.

### A-05: frequency of zero effective coupling

**Check.** Eq. 22 [C-004] with Table II couplings, with the qubit-coupler couplings scaled as EJc^(1/4) to the bias point, cancels |g12| = 0.0039 GHz at 3.665 GHz (mediated term 0.0039 GHz). Unscaled couplings would give about 3.38 GHz, so the paper's scaled form (Fig. 14, App. J) matters. No uncertainty is given (P-3); it would have to exceed 0.25 GHz to affect B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Eq. 22 and Table II.

### A-06: sign convention of the couplings

**Claim (verbatim).** "the couplings between pairs of the three elements are … gij ≈ −Ec,ij …" (Sec. II A, Eq. 7)

**Internal evidence.** Table II lists Ec,12 = −0.00033 GHz with g12 = −0.0039 GHz and Ec,1c = +0.0053 with g1c = +0.077. Eq. 7 as printed gives the opposite signs (about +0.0038 and −0.078 GHz). Eq. 11 also carries a plus sign on a term that Eqs. 12 and D3 carry with a minus (P-11).

**Literature.** Not needed.

**Alternatives.** A phase convention for the ladder operators would flip signs consistently; the paper states none that covers both.

**Standard practice.** One stated convention across equations and tables.

**Strongest reading.** Magnitudes are right and the physics of the fits is self-consistent with one convention (reproduced in checks/).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 7, Table II, Eqs. 11, 12, D3
- **Would settle it:** a corrected sign in Eq. 7 or Table II.
- **Summary:** Table II signs are opposite to Eq. 7; magnitudes agree.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
