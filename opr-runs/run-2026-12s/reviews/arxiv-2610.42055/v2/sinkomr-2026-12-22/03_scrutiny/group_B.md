# Group B

### B-01: quadratic power dependence

**Check.** The peak height grows as the square of the pump power while the base grows about linearly, as Fig. 4 shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Data follow a quadratic over the range with scatter of several per cent; no exponent fit is given.

### B-02: fit coefficient a

**Claim (verbatim).** "a fit with 𝑠 = 𝑎𝑃2 gives 𝑎 = (695.2 ± 9.9) × 10−9 Mcps mW−2" (Sec. 3.2)

**Internal evidence.** The red curve reads 0.81 Mcps at 1000 mW, so a = 8.1e-7 Mcps/mW². The stated value predicts 0.70 at 1000 mW and 0.86 at 1110 mW, where the data show 1.06.

**Literature.** Not needed beyond the paper.

**Alternatives.** A rescaled axis or another data set behind the number; neither is stated.

**Standard practice.** P-8 departs.

**Strongest reading.** The quadratic form stands; the printed coefficient does not match the figure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Refit and reconcile number and figure.
- **Summary:** The plotted fit corresponds to a ≈ 8.1e-7 Mcps/mW², not 6.95e-7.

### B-03: line disappears in air, pump unchanged

**Claim (verbatim).** "In air the 148.4-nm line disappears while the pump is unchanged" (Sec. 3.1; Fig. 3)

**Internal evidence.** Fig. 3 pump peak 4.3e6 (vacuum) against 3e6 (air). Loss of the 43.8° line is unambiguous.

**Literature.** The same air null is used elsewhere [C-001, C-002].

**Alternatives.** Pump drift between scans can explain the 30%.

**Standard practice.** P-4 complies.

**Strongest reading.** Air removes the harmonic and leaves the pump line present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** State the pump power in both scans.
- **Summary:** The harmonic vanishes in air, but the pump peak is about 30% lower in air.

### B-04: O2 absorption length

**Claim (verbatim).** "the absorption length of molecular oxygen at this wavelength [29], which is a few tens of micrometres at atmospheric pressure" (Sec. 3.1)

**Internal evidence.** No cross-section is given in the paper.

**Literature.** [29] not opened (C-011). From recollection only, a cross-section near 1.2e-17 cm² would give about 0.16 mm in air and 0.035 mm in pure O2 at 1 atm; a flag for checking.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** A few mm of air removes nearly all the light.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.1
- **Would settle it:** Read the cross-section at 148.4 nm from [29].
- **Summary:** The cited source was not opened; the value may apply to pure O2 rather than air.

### B-05: angular FWHM 0.36°

**Check.** σ = 0.152° gives FWHM 0.358°; the slit subtends 0.038°, so it barely broadens the line.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 inset
- **Summary:** 2.355 x 0.152° = 0.358°, consistent with the inset.

### B-06: spectral width about 0.6 nm

**Claim (verbatim).** "corresponding to a convolution-limited spectral width of about 0.6 nm rather than the intrinsic linewidth" (Abstract; Sec. 3.1; Sec. 4; Conclusion)

**Internal evidence.** Calculation: 0.358° x 3.19 nm/° (Eq. (3)) = 1.14 nm; x 2.86 nm/° (index) = 1.02 nm. The quoted 0.6 nm equals 0.36° x 1.7 nm/°, the value of A-04, although Sec. 3.1 says the calibration axis was used. The pump width (0.7° x 31 nm/° = 22 nm, stated "20 nm") does use that axis.

**Literature.** Dispersion from [C-010].

**Alternatives.** The width is set by beam size and divergence, as the paper says, so it only bounds the linewidth.

**Standard practice.** P-13 departs; P-2: no uncertainty.

**Strongest reading.** The width is instrumental, and the linewidth is below about 1.1 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 upper axis, Eq. (3); C-010
- **Would settle it:** Recompute with the calibration dispersion; a linewidth needs a resonant or interferometric measurement.
- **Summary:** 0.36° times the dispersion at 148.4 nm is 1.0 to 1.15 nm, about twice 0.6 nm.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
