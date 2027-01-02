# Scrutiny, group A: Samples, dose and design

### A-01: stable, homogeneous starting material

**Claim (verbatim).** "We here used an initially stable and homogeneous system [3] as starting material" (Summary, p8)

**Internal evidence.** No characterization is shown here. The 98 Gy/s two-time map is featureless (Fig. 4), but the 98 Gy/s SAXS intensity rises with time (Fig. 2; see C-02).

**Literature.** The publisher page of Ref. 3 refused access. Its Zenodo record says SAXS "largely denotes structural homogeneity on length scales of 31 nm to 900 nm" [C-001]; it does not say this of the 40 g/L gel used here, or anything about stability in time.

**Alternatives.** Slow swelling or ageing of the gel, or settling in the cell, would also change intensity with time.

**Standard practice.** An unexposed-spot time series at the lowest flux, with intensity normalized, would show stability (P-3).

**Strongest reading.** Networks of this family are reported homogeneous on 31-900 nm.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Summary, p8; C-001
- **Would settle it:** SAXS of this batch before and after the experiment, or the relevant section of Ref. 3.
- **Summary:** The published article of Ref. 3 was not opened; its data record states only general SAXS homogeneity.

### A-02: relative dose-rate scale

**Check.** 0.7^N gives 0.33, 1.38, 5.76, 11.76 and 24.0 % for N = 16, 12, 8, 6, 4, matching Table 1 (1.3 % is truncated rather than rounded). Table 1 dose rate divided by 0.7^N is constant (7.08e3 to 7.22e3 Gy/s). A silicon attenuation estimate from recalled constants (about 0.69 per 25 µm) agrees (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Table 1
- **Summary:** 0.7^N reproduces Table 1 and the listed dose rates scale with it, so relative dose rates are consistent.

### A-03: absolute dose rates

**Claim (verbatim).** "In total, we used four different conditions with a dose rate from 24 to 1704 Gy/s, which is calculated from the X-ray transmission through the Si-absorbers." (Summary, p8; Table 1; Eq. 2)

**Internal evidence.** Three inconsistencies (P-6, P-10). (i) Photon energy: 8.05 keV = 8050 x 1.602e-19 J = 1.290e-15 J. The paper uses 1.13e-15 J, which is 7.05 keV. (ii) Area: the beam is "200×200 µm" (p2), 4e-4 cm², but Eq. 2 uses A = 1e-4 cm², called "the exposed beam area". (iii) Arithmetic, N = 4: f = 1e11 x 0.2401 = 2.40e10 s^-1; 1 - exp(-8.245 x 1 x 0.1) = 0.562; mass = 1 g/cm³ x 1e-4 cm² x 0.1 cm = 1e-5 g. Then D = 1000 x 1.13e-15 J x 2.40e10 s^-1 x 0.562 / 1e-5 g = 1.52e3 Gy/s, not 1704. With the correct energy: 1.74e3; with the stated beam area as well: 4.3e2 Gy/s. "Five" conditions are listed (Table 1, Fig. 3), not four.

**Literature.** The formula's source was not opened [C-004]. The water attenuation coefficient at 8 keV is about 10 cm²/g in a search summary of the NIST table [C-010, unverified], not 8.245; this would raise the dose by about 14 %. It does not carry the verdict.

**Alternatives.** The beam on the sample may have been 100×100 µm, or the flux may refer to a different aperture; the paper does not say.

**Standard practice.** Measured flux at the sample (diode), stated footprint, and energy absorption (P-10).

**Strongest reading.** The five conditions are correctly ordered and in the ratios set by 0.7^N (A-02). The values in Gy/s are not established; with the paper's own beam size they would be about 4 times lower.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 2 and Table 1, p3-4; paper: beam size, p2
- **Would settle it:** The measured beam footprint and flux at the sample, and a corrected Table 1.
- **Summary:** The stated inputs do not give Table 1, the photon energy is wrong, and the area is four times smaller than the stated beam.

### A-04: fresh spot per measurement

**Check.** Standard procedure. The shift distance and number of spots per condition are not given; this limits replication (P-9) but not this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p3
- **Summary:** A plain procedural statement with nothing against it.

### A-05: isolating beam effects

**Claim (verbatim).** "By using different amounts of absorbers and varying exposure times, it is therefore possible to isolate the influence of beam-induced effects" (Experimental, p3)

**Internal evidence.** WAXS and SAXS used "1 pattern per second and 1 s exposure time" (p4); no other exposure time appears. All series last about 1000 s and the elapsed time is the only other variable, so at a given dose a higher rate always goes with a shorter elapsed time. The stated aim is the "influence of X-ray dose and dose rate" (p2), yet no quantity is plotted against accumulated dose. Comparing Fig. 3A (vector values) at equal nominal dose of 0.4 MGy: shift -0.022 (409 Gy/s, 978 s), -0.019 (835 Gy/s, 479 s), -0.009 Å^-1 (1704 Gy/s, 235 s). Neither dose alone nor rate alone collapses the data. The shifts are relative to each series' first 100-s block, which holds more dose at higher rate, so this comparison is only approximate.

**Defence.** The low-flux series (Fig. 2, left; Fig. 4, p6) do isolate beam-induced change from ageing over the same time. The paper's conclusion that higher X-ray intensity changes the sample stands on that comparison; the dose-rate question is carried by B-07.

**Literature.** None needed.

**Alternatives.** The differences at equal dose could be a dose-rate effect, a time-dependent process, or spot-to-spot variation.

**Standard practice.** Vary exposure duty cycle at fixed flux, or plot all series against dose (P-4).

**Strongest reading.** Changes seen at high flux and absent in the low-flux series over the same time are beam induced (WAXS, XPCS; the SAXS control drifts, C-02). Whether they follow dose or dose rate is not analysed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p3-4, Fig. 3A
- **Would settle it:** Plot all observables against accumulated dose, and add shuttered series that separate dose from elapsed time.
- **Summary:** Low-flux series separate beam-induced changes from unexposed behaviour in WAXS and XPCS; dose, dose rate and elapsed time are not disentangled.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
