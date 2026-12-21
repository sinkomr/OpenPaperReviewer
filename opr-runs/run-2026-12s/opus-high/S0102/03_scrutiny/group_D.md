# Group D: Ba3GdRu2O9, zero-field µSR

### D-01: Exponential plus Gaussian fits describe the Gd spectra

**Check.** Fig. 2b shows the fits following the data at 5, 10, 22 and 50 K. No goodness of fit or comparison with Eq. (2) is given (P-28). As a description the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fits shown follow the spectra; no model comparison is given.

### D-02: The Gaussian term is a static field distribution

**Claim (verbatim).** "where the Gaussian term represents a static distribution of local magnetic fields and the exponential term describes dynamic fluctuations" (p. 4)

**Internal evidence.** (1) σ(T) peaks at the transition (≈ 0.26 µs⁻¹ at 15 K) and falls on both sides (≈ 0.13 at 5 K, ≈ 0.105 at 50 K), with the same shape as λ(T) (Fig. 3d). A static width set by the ordered moment would grow below TN and saturate; a peak at TN marks critical dynamics. (2) σ is non-zero at 50 K, 3.5 × TN, where no static electronic fields are expected. (3) The width σ/γµ ≈ 1.2–3.1 G (calculation) is nuclear-dipolar in size, against the paper's own calculated 3248 and 5095 G at the Gd sites (p. 9). (4) Below TN ≈ 69 % of the sample asymmetry is lost (Fig. 3c), so the Gaussian lives in the remaining ≈ 1/3, the polarization along the local field, which static fields in a powder do not relax (C-001).

**Literature.** C-001 (1/3 tail; static vs dynamic relaxation).

**Alternatives.** The Gaussian is a phenomenological description of slow dynamics of the tail (with possible nuclear contribution), or a background-correlated term (A-03).

**Standard practice.** An LF scan to test whether the Gaussian decouples at fields of order σ/γµ (a few G for a static origin) (P-24). No LF data for Gd were taken.

**Strongest reading.** The tail of the Gd spectra has a Gaussian-like slow relaxation whose rate peaks at TN.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-01
- **Basis:** paper: Fig. 3c,d; p. 9; C-001
- **Would settle it:** LF scans at 5 K from 0 to 50 G: a static Gaussian of 1–3 G width decouples by ≈ 10–20 G, a dynamic one does not.
- **Summary:** σ peaks at TN like λ, is non-zero at 50 K, is 1–3 G wide against 3–5 kG calculated fields, and sits in the 1/3 tail, where static fields do not relax.

### D-03: Ba3GdRu2O9 is a comparatively homogeneous antiferromagnet

**Claim (verbatim).** "In contrast, Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution." (Abstract)

**Internal evidence.** What the data establish: below ≈ 12–15 K the sample asymmetry falls by ≈ 69 % (Fig. 3c), at or above the 2/3 of bulk quasi-static order, and λ and σ peak at 15 K (Fig. 3d). That shows bulk magnetic order near 14.5 K. The evidence offered for homogeneity is the Gaussian shape (D-02, contradicted as a static width), the A1/A2 ratio of 0.5 (E-02, contradicted by the paper's own two 24l sites), and the smoothness of the asymmetry (D-05, unsupported). The Gd and Ho compounds show the same main µSR signatures: lost asymmetry of ≈ 2/3 or more below the ordering temperature, a rate peak at it, two-component relaxation of what remains, and finite relaxation well above it (Gd λ ≈ 0.38 µs⁻¹ at 50 K). Only 11 temperatures were measured, none below 5 K, with an 11 % background (A-03), and no LF data. "Antiferromagnetic" comes from earlier bulk measurements; no magnetic structure is known for this compound (C-005: the R and Ru ordering is "speculated").

**Literature.** C-005.

**Alternatives.** The Gd ground state is as inhomogeneous as the Ho one, or more so; the ISIS data, which lose the ordered-state precession in both compounds, cannot tell.

**Standard practice.** The same model on both compounds, LF scans, and ideally continuous-source ZF data to see the precession (P-6, P-13, P-24).

**Strongest reading.** Ba3GdRu2O9 orders magnetically in essentially its full volume near 14.5 K, with one transition in the range measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-02, E-02
- **Basis:** paper: Fig. 3c,d; Fig. 4; p. 9; C-005
- **Would settle it:** ZF at a continuous source below 14.5 K to resolve the precession and its linewidth, plus LF scans at 5 K.
- **Summary:** Bulk order at ≈ 14.5 K is shown; the homogeneity arguments (Gaussian width, 1:2 ratio, smoothness) do not hold up.

### D-04: Loss of initial asymmetry below 14.5 K

**Check.** Fig. 3c: A1 falls from ≈ 6.6 % (15 K) to ≈ 1.9 % (12 K) and A2 from ≈ 4.8 % to ≈ 3.4 %; the sum is ≈ 5.0–5.5 % below 12 K vs ≈ 16.9 % at 50 K. The reduction is clear. TN = 14.5 K agrees with C-005.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-005
- **Summary:** Initial asymmetry drops sharply between 15 and 12 K.

### D-05: Smooth asymmetry means a continuous, homogeneous transition

**Claim (verbatim).** "The smooth variation of the asymmetry suggests that the magnetic transition develops continuously rather than abruptly and remains consistent with a homogeneous magnetic phase." (p. 5)

**Internal evidence.** In Fig. 3c the main change happens between two adjacent points, 15 K and 12 K (A1 6.6 → 1.9 %), so at 3 K spacing the data cannot distinguish a continuous from an abrupt transition. Smoothness of a volume-averaged amplitude does not bear on spatial homogeneity in any case.

**Literature.** None.

**Alternatives.** An abrupt transition at 13–14 K would look the same at this spacing.

**Standard practice.** A fine temperature scan through TN (P-22).

**Strongest reading.** The asymmetry falls between 15 and 12 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-04
- **Basis:** paper: Fig. 3c
- **Would settle it:** ZF measurements every 0.5 K from 11 to 16 K.
- **Summary:** The asymmetry change falls between two points 3 K apart, so neither continuity nor homogeneity follows.

### D-06: Rate peak at 14.5 K is critical slowing down

**Check.** λ peaks at ≈ 2.25 µs⁻¹ at 15 K (Fig. 3d), at the temperature where the asymmetry is lost (Fig. 3c), as expected for critical slowing down at an ordering transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Summary:** The exponential rate peaks at the ordering temperature.

### D-07: Single ordering at TN = 14.5 K for Gd

**Check.** [22] (C-005, full text) gives an ordering at 14.5 K for Ba3GdRu2O9; the µSR data show one transition between 5 and 50 K (Fig. 3c,d). [21] could not be opened (C-008).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-005
- **Summary:** One ordering near 14.5 K, consistent with the cited bulk work and the µSR data.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (E-06), D-03 (F-01, F-04, F-05)
- Registry changes made in this phase: none
