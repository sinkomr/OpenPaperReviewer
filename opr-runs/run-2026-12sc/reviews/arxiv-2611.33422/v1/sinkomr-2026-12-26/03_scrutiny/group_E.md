# Group E: Tight binding and susceptibility

My Lindhard recalculation (static, T = 0, η = 0.1 eV, 96³ grid, Table II) reproduces the shape of both panels of Fig. 4, at about ten times the plotted magnitude.

### E-01: parameters determined from ARPES

**Claim (verbatim).** "Tight-binding model parameters determined from ARPES data. Fit parameters were obtained by fitting data measured at doping levels of y = 0.13 for BPBO and x = 0.37 for BKBO." (Table II)

**Internal evidence.** No fit is shown and no uncertainties are given. BKBO: the bands hold 0.63 electrons (1 − x = 0.63), and E0 = 0.2411 eV equals, to four figures, what the published calculated-band fit with its rigid-band Fermi level gives at x = 0.37 [C-006]; the other BKBO values are close to that fit. BPBO: 0.24 electrons against y = 0.13, and a contour at 0.56–0.62 π/a against 0.53 for the points in Fig. 3e.

**Literature.** The parametrization is from [C-006], which fits calculations, not ARPES.

**Alternatives.** A fit constrained near E_F at one k_z leaves the three-dimensional band poorly fixed.

**Standard practice.** Show the fit over the data and the resulting filling (P-18).

**Strongest reading.** The BKBO parameters describe a band of the right filling; how far either set was fitted to these data is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 3e; C-006
- **Would settle it:** the fitted dispersions over the measured ones, with parameter uncertainties.
- **Summary:** The fit is not shown, and the BPBO set gives nearly twice the expected filling.

### E-02: nesting and susceptibility peak

**Check.** Ref. [7], read in preprint, reports a dominating static susceptibility peak at (π, π, π) near perfect nesting for the calculated parent bands [C-008]. Refs. [37], [38] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref. [7] reports the peak.

### E-03: maximum at R

**Check.** Fig. 4 and the recalculation both have the largest −Re χ0 at R. The text writes Re χ0 where −Re χ0 is plotted. For BKBO the maximum exceeds the M–R plateau by only about 1%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from Table II.

### E-04: BKBO peak higher

**Check.** 0.085 against 0.033 in Fig. 4 (ratio 2.6); the recalculation gives 2.3. Absolute values are about ten times smaller than mine, which affects no comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Higher in Fig. 4 and on recalculation.

### E-05: BKBO peak more prominent

**Claim (verbatim).** "The peak in the BKBO sample is … more prominent than in BPBO." (p. 5)

**Internal evidence.** Read from Fig. 4: BKBO R = 0.085, neighbouring plateau 0.084 and dip 0.082, so as a local peak it stands about 4% above its surroundings; BPBO R = 0.033, neighbouring minimum at M 0.0255, about 28% above. Measured from the Γ value instead, BKBO's rise is larger (about 1.7 times Γ against 1.5 for BPBO, and three times larger in absolute terms).

**Alternatives.** Two readings of "prominent": height above the whole curve (holds) or distinctness from neighbouring wavevectors (does not).

**Standard practice.** (P-12).

**Strongest reading.** BKBO's susceptibility and its rise toward R are larger; its peak at R is much less distinct than BPBO's.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** say which sense of prominence is meant.
- **Summary:** Larger rise from Γ, but as a local peak BPBO's is far sharper.

### E-06: shoulders match Q

**Claim (verbatim).** "The locations of these shoulders are in reasonable quantitative agreement with the scattering wavevectors of Q = 0.667 Q0 and Q = 0.575 Q0 that we arrive at in the simulations" (p. 5)

**Internal evidence.** Taking the shoulder as the flattest point on R–Γ, digitized Fig. 4 gives 0.79 Q0 (BKBO) and 0.75 Q0 (BPBO), ±0.03; the recalculation gives 0.77 and 0.73. The differences from 0.667 and 0.575 are about 0.12 and 0.17, and the two shoulders nearly coincide while the two Q differ by 0.09.

**Alternatives.** A different definition of the shoulder, such as the onset of the steep fall (about 0.65–0.70), would bring BKBO close but leaves BPBO at about 0.7 or higher.

**Standard practice.** State how the position was read (P-11).

**Strongest reading.** Both curves have a shoulder on ΓR, in the same order as the two Q.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Table III
- **Would settle it:** mark the shoulder positions on Fig. 4 with the criterion used.
- **Summary:** Shoulders sit near 0.75–0.79 Q0, not at 0.575 and 0.667.

### E-07: susceptibility supports the breathing-distortion origin

**Claim (verbatim).** "An analysis of the Lindhard charge susceptibility based on the ARPES spectra lends further support to the notion that the scattering derives from the breathing distortions of the parent phase." (Conclusions)

**Internal evidence.** Fig. 4 shows a maximum at R for non-interacting bands. That is a property of the band shape, shared with the parent compound [C-008]. It does not involve the measured modulations; the more specific link to the modelled Q (E-06) holds only loosely.

**Literature.** [C-008].

**Alternatives.** A maximum at R is expected from the bands whether or not any breathing fluctuation scatters the electrons.

**Standard practice.** Conclusions no stronger than results (P-9).

**Strongest reading.** The doped bands keep a tendency toward a (π, π, π) instability.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 4
- **Would settle it:** a prediction from χ0 that the ARPES data could fail.
- **Summary:** It shows a band tendency toward R, not the source of any observed scattering.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06
- Registry changes made in this phase: the peak comparison was split into E-04 (higher) and E-05 (more prominent).
