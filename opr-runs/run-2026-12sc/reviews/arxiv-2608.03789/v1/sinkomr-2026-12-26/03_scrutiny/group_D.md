# Phase 3: group D, On-sky sensitivity

### D-01: on-sky NET

**Claim (verbatim).** "The typical value across the detectors (median of medians) is 106 mK √s." (Sec. 4.2, p.12; Sec. 5)

**Internal evidence.** Fig. 10a shows per-detector values; devE only; 5-10 Hz. The footnote says a beam dilution correction "must be applied" but not whether or how large. Sec. 5 calls it a "mean", Sec. 4.2 a median of medians. No uncertainty is given.

**Literature.** The companion paper defines G_k = Tb/A_k × e^(-τX) with Tb from planet models and a Gaussian-beam, disc-source fit; it propagates a calibration uncertainty dominated by δτX (δτ/τ = 0.2) [C-003]. Its text does not show whether A_k is the disc surface amplitude (dilution handled) or the observed peak (not handled).

**Alternatives.** Hypothesis: if A_k is the observed peak, temperatures are too high by 1/[1-exp(-ln2 (d/θ)²)], about 18 for a 2.3 arcsec disc and 8 for a 3.6 arcsec disc in an 8 arcsec beam (assumed sizes). E-02 shows an excess of that order. It would be falsified by the gain code or by recovering Neptune’s model Tb after correction.

**Standard practice.** State the reference plane, source filling, atmosphere correction and calibration error (P-22). (P-3, P-4, P-22, P-23, P-24)

**Strongest reading.** In the pipeline’s temperature scale, the median devE channel reaches about 106 mK√s at 5-10 Hz. This band does not describe the 10-15 s switching used for spectra, where 1/f and drift dominate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2, footnote §; C-003
- **Would settle it:** Gain equation with the dilution factor shown, and calibration uncertainty on the NET.
- **Summary:** 106 is a median in the adopted gain scale; the temperature reference, dilution correction and uncertainty are not given.

### D-02: two NET methods agree

**Claim (verbatim).** "The results are similar to those obtained from the timestreams; the median values per detector range from ∼70 to 360 mK √s, with a typical value across the detectors of 115 mK √s." (Sec. 4.2, p.12; Sec. 5)

**Internal evidence.** 115/106 = 1.085. Both methods use the same gains, so a calibration error moves both together. Panel a has a sharp lower edge near 70 mK√s that panel b (down to about 35) lacks; no cut is described.

**Literature.** None needed.

**Alternatives.** A plotting limit or selection floor in panel a.

**Standard practice.** Say whether panel a is truncated (P-17). (P-12, P-18)

**Strongest reading.** As written: the medians from two noise estimators are similar.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2, p.12; Sec. 5
- **Summary:** Medians of 115 and 106 differ by 8%; the two share gains, so this tests the noise estimate only.

### D-03: NET rises with loading

**Check.** Pixel extraction from the embedded Fig. 10: within each frequency column, the median NET for 1-exp(-τX) ≥ 0.42 is 1.34 times that for ≤ 0.30 (timestreams) and 1.33 (maps). Overplotted points make this approximate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within frequency columns, high-extinction points are about 1.3 times higher.

### D-04: wave noise as cause

**Claim (verbatim).** "as expected, due to the increase in wave noise." (Sec. 4.2, p.12; Fig. 10 caption)

**Internal evidence.** No separation of noise terms is shown.

**Literature.** The companion pipeline multiplies data by e^(+τX) [C-003].

**Alternatives.** With that correction, NET at constant detector noise scales as e^(τX) = 1/(1-u), u = 1-exp(-τX). From u = 0.2 to 0.45 this is 1.82/1.25 = 1.45, already as large as the observed ∼1.3. This assumes Fig. 10 uses the corrected gains. Responsivity change with loading is another term.

**Standard practice.** Plot NET before the atmosphere correction. (P-7, P-24)

**Strongest reading.** Sky-referred NET is higher at higher extinction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; C-003
- **Would settle it:** Fig. 10 without the e^(τX) factor.
- **Summary:** Atmosphere-corrected gains alone raise NET by a similar factor, and no noise budget is shown.

### D-05: reasons for lower on-sky sensitivity

**Claim (verbatim).** "This reduction in sensitivity compared to that measured at the cryostat aperture is attributable to factors such as suboptimal optical coupling, losses at the four warm mirrors in the cabin, antenna surface roughness, and atmospheric uncertainties,7" (Sec. 5, p.13)

**Internal evidence.** The gap is 106/7.1 = 15 (10 mK/√Hz /√2 = 7.07 mK√s, checked). No efficiency, Ruze factor, transmission or beam-filling factor is given.

**Literature.** The companion paper defers noise performance to another paper and gives no budget [C-003].

**Alternatives.** An illustrative estimate with assumed factors (wave noise 1.3, atmosphere e^(τX) 1.5, mirrors 0.66, surface 0.55, spillover 0.5) gives 7.1×1.3×1.5/(0.66×0.55×0.5) = 76 mK√s: the listed effects could give most of the factor, or a gain-scale term (D-01) could. The beam-filling lab load and the point-source sky calibration are not the same reference.

**Standard practice.** A multiplicative budget with measured or modelled entries. (P-7, P-22)

**Strongest reading.** On-sky NET in the pipeline scale is about 15 times the cryostat-window value; the split among causes is unknown.

**Phase 7.** Severity lowered from Major. Sec. 4.2 (p.11) and Sec. 5 (p.13) offer an open list (“several factors”, “factors such as”), not an apportioned budget; the measured 10 mK/√Hz and 106 mK√s do not depend on how the gap divides. A caveat that no factor is quantified leaves the conclusions standing. Sec. 4.2 also lists “the sky loading being much higher than the cold load” (see B-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5; C-003
- **Would settle it:** A sensitivity budget closing the factor of 15.
- **Summary:** No factor is estimated, and ref 7 contains no sensitivity budget.

### D-06: consistency with other LMT instruments

**Claim (verbatim).** "and is roughly consistent with values measured from other LMT instruments." (Sec. 5, p.13)

**Internal evidence.** Nothing in the body compares with any other instrument.

**Literature.** No citation.

**Alternatives.** Continuum NETs cannot be compared with R ∼ 200 channels without scaling by bandwidth.

**Standard practice.** Name the instrument, value and scaling. (P-10)

**Strongest reading.** Nothing established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5, p.13
- **Would settle it:** A table of LMT sensitivities scaled to equal bandwidth.
- **Summary:** No instrument, value or reference is given.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
