# Group E scrutiny

### E-01: recoil limits to 5 MeV and 20 keV

**Claim (verbatim).** "These data also yield among the first terrestrial limits on dark matter scattering off nuclei and electrons, down to 5 MeV/c2 and 20 keV/c2 , respectively." (abstract; Fig. 5)

**Internal evidence.** The limits use analysis efficiency (notice). Free recoil for 5 MeV on Al reaches at most q²/2M = 13.6 meV, at the 13 meV edge, so the low-mass end depends on the multiphonon tail and on extrapolated resolution (A-07). The excluded region at 5 MeV sits against the 1e-25 cm² plot ceiling. Fig. 5 shows ≈5.5 MeV and ≈21 keV.

**Literature.** [C-006] gives the compared limits.

**Alternatives.** Attenuation in the atmosphere and enclosure can remove the signal (E-03).

**Standard practice.** Recoil limits near threshold need a validated efficiency, calibrated response and attenuation estimate (P-8, P-11).

**Strongest reading.** The measured spectrum can constrain some cross sections; the masses and values are not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: v2 notice; Fig. 5; p.10–11
- **Would settle it:** Corrected efficiency, limits under alternative resolution forms, and an attenuation calculation.
- **Summary:** rest on efficiency estimates in doubt, an extrapolated energy response and an uncomputed attenuation ceiling

### E-02: exposure 1.33 ng·day

**Claim (verbatim).** "with a total exposure of 1.33 ng · day." (p.9)

**Internal evidence.** No mass or volume is stated.

**Literature.** [C-001] estimates 11 µm³ of Al per pixel: 29.7 pg at 2.70 g/cm³; × 41 = 1.22 ng; × 22/24 = 1.12 ng·day. 1.33 needs 13.1 µm³ (or about 26 h).

**Alternatives.** A different volume estimate for this array may be used.

**Standard practice.** State mass and live time (P-6).

**Strongest reading.** An exposure near 1.1–1.3 ng·day; if 1.12, the cross-section limits are 19% weaker.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p.9
- **Would settle it:** The per-pixel Al volume and live time used.
- **Summary:** array design values give about 1.12 ng·day for 41 pixels and 22 h

### E-03: new parameter space below overburden limits

**Claim (verbatim).** "New parameter spaces below the overburden limits [42, 43] are excluded for electronic scattering with a light mediator and nuclear scattering with a heavy mediator" (p.11)

**Internal evidence.** The ceilings are 1e-25 (nucleon) and 1e-23 cm² (electron), described as 'potential' attenuation. The excluded regions lie within a factor of about 3 of them.

**Literature.** [42] treats DM above 1e5 GeV [C-008]; [43] treats DM-electron detectors for masses of order MeV and above, with much higher thresholds [C-007]. Neither gives a ceiling at 5 MeV–100 MeV nuclear heavy mediator at 13 meV threshold, or at 20 keV.

**Alternatives.** Estimate of this review: a 1033 g/cm² N2 column is 4.4e25 nuclei/cm². With coherent σ_N = A²σ_n = 196σ_n, σ_n = 3e-26 gives about 260 scatters; at 2m/M ≈ 8e-4 energy loss each, a 5 MeV particle keeps about 82% of its energy on a straight path (more is lost on a random walk). Whether enough flux above threshold survives needs simulation. For a light mediator at 20 keV, low momentum transfer enhances scattering strongly.

**Standard practice.** A surface experiment needs its own critical cross section (P-11).

**Strongest reading.** Exclusions would hold if attenuation is small at these cross sections, which is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-007; C-008; paper: Fig. 5, p.11
- **Would settle it:** A Monte Carlo of transport through atmosphere and apparatus for each mediator and mass.
- **Summary:** no attenuation is calculated; the cited works do not cover these masses

### E-04: record lowest mass

**Check.** The record depends on E-01 and E-03. QROCODILE reports masses down to 30 keV [C-006]; the paper's 18 MeV nuclear floor is not what Fig. 5 shows (about 15 MeV).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-03
- **Basis:** paper: v2 notice; Fig. 5; C-006
- **Would settle it:** Corrected limits with attenuation.
- **Summary:** depends on the two preceding claims

### E-05: optimum interval up to 5× stronger

**Check.** No figure compares the two methods, nor is it said how they are combined; choosing the better at each mass would need a correction.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9–11
- **Would settle it:** Both curves and the combination rule.
- **Summary:** no comparison is shown

### E-06: rate calculation agrees within factor two

**Check.** Ref. [56] exists and treats ideal Al at 10 and 30 meV thresholds [C-013]; the paper's reproduction is not displayed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.13; C-013
- **Would settle it:** An overlay of the two rate calculations.
- **Summary:** the comparison is not shown

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
