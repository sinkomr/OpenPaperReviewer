# Group C: low-temperature linewidth

### C-01: broadening below Tc

**Check.** Fig. 2 shows σ rising below Tc in both samples at low fields and at all fields up to 8 T. For a type-II superconductor this is the vortex-state field distribution; "lattice" does not imply that long-range order was shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The low-temperature broadening is plain in both samples.

### C-02: raw σ(4 K, H)

**Check.** Fig. 3(a,b): xF falls from 0.716 to 0.503 at 2 T then rises to 0.587 at 8 T; xH goes 0.510, 0.457, 0.459, 0.586, 0.712, 0.649, 0.601. The description matches, and the xH maximum is visible before any subtraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted values.

### C-03: quadrature subtraction

**Claim (verbatim).** "The superconducting contribution to the µSR linewidth was then obtained by subtracting the normal-state contribution in quadrature" (p. 3)

**Internal evidence.** Recomputing sqrt(σ² − σn²) from the measured values reproduces Fig. 3(c,d) to 0.001 µs⁻¹, so σn is the measured high-temperature point, not the Eq. (1) curve. Using the curve changes σsc by up to 0.02 µs⁻¹.

**Literature.** Quadrature subtraction of independent Gaussian widths is standard.

**Alternatives.** The subtraction assumes the normal-state broadening is unchanged below Tc. A Knight shift from spin susceptibility can fall on pairing, and its anisotropic part with it (P-14); and the Knight-shift and vortex fields in a grain need not be independent. At 8 T the subtracted term (0.455 µs⁻¹) exceeds the resulting σsc (0.39 µs⁻¹), so high-field σsc is sensitive to this.

**Standard practice.** A careful analysis states the assumption, or measures the shift through Tc.

**Strongest reading.** σsc is established as defined, under the assumption of temperature-independent normal-state broadening. The 3 T maximum in xH survives linear subtraction (0.36, 0.30, 0.29, 0.39, 0.48, 0.32, 0.15) and no subtraction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Eq. (2), Fig. 3
- **Would settle it:** Knight shift and linewidth through Tc at 3 and 8 T.
- **Summary:** Valid only if normal-state broadening does not change below Tc, which is assumed and not stated.

### C-04: monotonic decrease in xF

**Check.** σsc: 0.712, 0.588, 0.528, 0.479, 0.461, 0.430, 0.394 µs⁻¹ from 0.1 to 8 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All seven points decrease.

### C-05: maximum near 3 T in xH

**Claim (verbatim).** "whereas the SC2 (xH = 0.25) sample develops a pronounced local maximum near 3 T." (abstract)

**Internal evidence.** σsc rises from 0.427 (1 T) to 0.673 (3 T) and falls to 0.394 µs⁻¹ (8 T), seen also in Fig. 2(d) temperature scans. The step is about 50 times the reading uncertainty. No statistical errors are shown (P-3). The field grid (2, 3, 5 T) locates the maximum only to between 2 and 5 T.

**Literature.** Unusual compared with the ideal vortex lattice, where the variance above very small reduced fields decreases [C-011].

**Alternatives.** As an observation it is not an artefact of the subtraction (C-03). Its cause is judged in F-01.

**Standard practice.** Error bars and spectra would be expected (P-12); the size of the effect makes them unlikely to change the reading.

**Strongest reading.** As written, at the sampled fields.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A large non-monotonic feature, present in raw and subtracted data at 4 K.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05
- Registry changes made in this phase: none
