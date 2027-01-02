# Group C: Critical-current extraction

### C-01: AH relation gives an independent Ic

**Claim (verbatim).** "yields an independent measurement of Ic via the Ambegaokar-Halperin relation for overdamped junctions in the thermal regime" (p. 1)

**Internal evidence.** IcAH is computed from R0/RN of the same sweep, with Te = 460 mK chosen so that IcAH matches the dV/dI peak in 1L. It is therefore not independent of the peak. Eq. (1) itself is the standard zero-bias AH result and is correct (checked numerically).

**Literature.** AH 1969 could only be checked by record [C-008]; the formula used here was verified by solving the noisy overdamped-junction equation two ways (continued fraction and Fokker-Planck, agreeing to 6 digits).

**Alternatives.** The measured dV/dI(I) is not the AH curve. At 0.195 T, AH with Ic = 34.3 nA and Te = 460 mK puts the peak at 49 nA with height 1.13 RN; the data peak at 32-34 nA with height about 1.6 RN (figure in the synthesis). A free fit of the AH curve to |I| < 70 nA gives Ic = 21-26 nA and Te = 210-280 mK in 1L, with residuals of 80-105 Ω rms.

**Standard practice.** P-24 departs: only the zero-bias point is used.

**Reply for the authors.** p. 4 states that I0^-2 is monotonic, so any skew of R0/RN reflects the skew of Ic whatever Te is. That holds: what the finding changes is the absolute Ic and Te, so it calls for an uncertainty and a caveat.

**Strongest reading.** R0/RN is a monotonic proxy from which an Ic can be inferred if the RSJ-with-noise model and a Te are assumed; the absolute value is model-dependent at the level of about 30%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3c; C-007
- **Would settle it:** Fit the full dV/dI(I) with a model that reproduces it, or measure the electron temperature independently.
- **Summary:** Same-sweep, Te-calibrated estimate; the AH curve does not reproduce the measured dV/dI.

### C-02: dV/dI peak marks Ic

**Claim (verbatim).** "In an overdamped junction, the differential resistance is predicted to peak at an applied current I ≈ Ic" (p. 1)

**Internal evidence.** True without thermal noise. At the paper's own parameters the AH model places the maximum at 1.4 Ic in 1L (γ = ħIc/(e kB Te) = 3.6) and near 3 Ic in 2L (γ = 1.2; 35 nA for Ic = 11.4 nA).

**Literature.** Tinkham was not opened.

**Alternatives.** Not applicable.

**Standard practice.** State the noise-free limit.

**Reply for the authors.** p. 2 calls the peak an estimate, "I ∼ Ic", and the skew conclusions rest on R0/RN (p. 4), not on the peak. This limits the finding to the absolute calibration.

**Strongest reading.** The peak is an order-of-magnitude marker of Ic; in the thermal regime the paper invokes it need not sit at Ic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1, Eq. (1)
- **Would settle it:** Compare the peak position with the AH curve at the fitted γ.
- **Summary:** With the stated thermal smearing the AH peak lies well above Ic, so the peak cannot calibrate Te as used.

### C-03: Te = 460 mK from the 1L peak

**Claim (verbatim).** "we estimate Te by fitting IcAH to the clearly resolved Ic peak in 1L" (p. 4; value in Fig. 3 caption)

**Internal evidence.** The code fixes T = 460 mK by hand [C-007]; with it IcAH = 34.3 nA against a peak of 32-34 nA at 0.195 T. No uncertainty is given.

**Literature.** None.

**Alternatives.** The premise that the peak is at Ic fails within AH (C-02). The full-curve fit prefers 210-280 mK, near the 250 mK bath, but fits poorly, so neither value is established.

**Standard practice.** An independent thermometry or a stated range.

**Reply for the authors.** Te is an effective calibration: the skew does not depend on it (p. 4, monotonic relation), and the theory curve of Fig. 3d depends only on the ratio of the theory scale to Te (D-03). No conclusion changes; Te and the absolute Ic need a stated uncertainty.

**Strongest reading.** 460 mK is the value that makes IcAH coincide with the peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-007
- **Would settle it:** Independent determination of Te (noise thermometry, or switching statistics versus bath temperature).
- **Summary:** Te rests on equating the peak with Ic, which the AH model at that Te contradicts.

### C-04: Same Te reproduces 2L

**Check.** In 2L, IcAH is computed from R0/RN using the same Te, so agreement with R0/RN holds for any Te. The one independent check, the peak position, is 23-25 nA at 0.295 T against IcAH = 11 nA [C-007].

A second reading is that the theory curve with this Te also matches the 2L data (R0/RN rms 0.05); the model parameters were chosen with 2L included, so that does not test Te either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: footnote 38; C-007
- **Would settle it:** A 2L observable not used in the inversion.
- **Summary:** The inversion reproduces its input by construction; the 2L peak differs by a factor of two.

### C-05: R0/RN isolates CdGM behaviour

**Claim (verbatim).** "As a result, the ratio R0 /RN effectively isolates the behavior of the CdGM analogs." (p. 4)

**Internal evidence.** No calculation of RN(B) or test is offered. Measured RN changes by about 25% across 1L and is itself asymmetric [C-007]; the model curve uses Eq. (1) on Icth and computes no RN.

**Literature.** None.

**Alternatives.** RN can carry field dependence from the core states and from the above-gap window chosen.

**Standard practice.** Show R0(B) and RN(B) separately.

**Strongest reading.** R0/RN is a reasonable normalized observable; its skew is also present in R0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-007
- **Would settle it:** RN(B) from data and model shown separately.
- **Summary:** Asserted; RN itself varies and is asymmetric in the data.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
