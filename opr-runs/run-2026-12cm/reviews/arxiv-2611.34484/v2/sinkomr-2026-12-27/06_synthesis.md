# Review of "Mode-resolved spin-wave spectroscopy by a single paramagnetic center"

| | |
|---|---|
| Paper | arXiv:2611.34484v2 (Fourniols et al.) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reads the spin-wave spectrum of a YIG microdisk through the small change in static stray field that precession produces, sensed by a single NV centre with a second microwave tone. The demonstration itself holds: radial modes are clearly resolved, the Kittel shift is a rigid ESR shift, and the relative mode spacings agree with a dipolar model. The quantitative statements around it are weaker than written. The single most important reason is that the frequencies do not fit one consistent bias-field scale: the paper's own measurements and predicted markers at the stated fields differ by up to 8 mT, so the parameter-free agreement in absolute frequency and field dependence is not shown. The smallest cone angle, the linearity of the spectrum, the angle calibration and the "atomic-size" resolution also hold only in narrower forms. The mode maps agree with the model only qualitatively (the measured profile is clearly flatter than the predicted one), and "far below" earlier values is not shown.

**In plain language.** A tiny quantum sensor in diamond can pick out the separate "notes" at which the magnetization of a small magnetic disk rings. That part works. Several numbers that say how precise and how gentle the measurement is are not yet backed up, and the stated magnetic fields do not match the measured frequencies.

## 2. What the paper establishes

- Separated radial spin-wave modes are recorded with one NV centre (D-01), consistent with a uniform drive selecting azimuthally uniform modes (D-03).
- The signal is a rigid shift of the ESR line (A-05); a resonance is still seen at the weakest drive shown, −7 dBm (B-03).
- At high power the line bends as a Kerr nonlinearity predicts (B-01, B-02).
- The static field of the disk follows the cylinder formula with position (E-01), while the mode frequency does not move with the tip (E-02).
- The mode-0 map changes sign near 0.7 of the radius (E-04).
- The Kittel ridge is linear in field, with compression of the higher modes toward saturation (D-05).
- The coefficient −0.053 of Eq. (1) was reproduced independently (C-02), as were 0.723 and the 0.7 reversal radius for the assumed profile.
- The relative mode spacings agree with the WKB model to about 3% in the review's own calculation (part of D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Stated fields, measured frequencies and model markers do not agree (A-04, D-04)

For a saturated disk, f_Kittel − γH0 should be nearly constant. From the paper: −4.45 GHz (Fig. 1e, 0.185 T), −4.50 (Fig. 2c, 0.200 T), −4.55 (Fig. 3c dot, 0.216 T), −4.68 (Fig. 2b, 0.280 T). At 0.185 T, Figs. 1e and 2c give 0.857 and about 0.818 GHz. The review's solution of Eq. (4) with Table I gives the same mode spacings as the paper to about 3% but Kittel frequencies offset by +106 MHz (0.280 T), −26 MHz (0.216 T) and −102 MHz (0.1911 T). Reproducing the markers needs about 0.2763, 0.2169 and 0.1947 T. Fig. 2c shows predictions at a single field, 0.1911 T, not explained in the text. So "no adjustable parameters" and agreement in field dependence are not shown. Resolution: give the field calibration and the values used in the model.

#### I-2: The angle floor and the comparison with earlier work (B-05, B-06)

No measurement labelled 1° is shown. The weakest-drive dip is about 7 µT: 1.25° by scaling the drive calibration, 2.3° by the paper's Eq. (1). Ref. 23 [C-001], read as arXiv v1, already reports about 2° (read from its Fig. 5k) from the static dipolar field with NV centres, in the linear regime, in a different material and with an NV ensemble. "Far below previously reported values" is not shown against it: the margin is at most a factor of two. Resolution: a measured noise floor converted to angle, and a numerical comparison.

#### I-3: The two angle estimates disagree and the explanation is only partly shown (C-05)

The paper gets 14° from the Kerr shift and 10° from the ESR shift. Its figures show 87 MHz (not 80) and 3.5-3.75 MHz (rounded to 4), which give about 15° and 9-10° (C-03). Fig. 3e does show a profile flatter than assumed; a profile fitted to it by the review narrows the ratio from 1.4 to about 1.25 (C-04). That the flattening grows with power, or applies at the Fig. 1e conditions, is not shown, and the thickness explanation has no calculation. Resolution: profiles at several powers, or a micromagnetic model.

#### I-4: Linearity and 2 MHz width of the mode spectrum are not demonstrated (D-02)

The 2 MHz is one Kittel line at −7 dBm with no fit shown. Fig. 2b is taken at −5 to +7 dBm with half widths of roughly 3-5 MHz or more. Its Kittel peak of about 35 µT implies, through Eqs. (1) and (3) with the assumed profile, a Kerr shift near 8 MHz, several times the linewidth. Because those two relations do not close (I-3), this number is uncertain by a factor of about two; independently of those relations, the peak is 1.5-2 times the signal at the −3 dBm onset of bistability after allowing for height, and no power-independence test is shown. Resolution: repeat at lower powers.

#### I-5: The measured mode profile does not agree quantitatively with the model (E-03)

The abstract claims quantitative agreement. In the review's radial average of Fig. 3e, the Kittel-mode signal relative to the centre is 0.93 at 0.4R and 0.67 at 0.5R; the prediction in Fig. 3d gives 0.51 and 0.31. Sign pattern and reversal radius agree; the shape does not. The paper itself (p. 3) says the profile flattens near the center, but no model of that is compared. Resolution: radial averages at low power against a stated model in µT.

#### I-6: Resolution is not atomic (F-01)

The NV is micrometres above the disk and reads a field integrated over it. Resolving power in scanning NV magnetometry is limited by the probe-sample distance [C-004].

#### I-7: "Quantitative, intrinsic" rests on the points above (F-03)

Mode-resolved, MHz-scale spectroscopy is shown; calibrated angle, absolute frequency and linearity are not yet.

## 4. Minor and cosmetic points

- A-01: R = 84 µm here; the abstract of the cited disk study gives 80 µm [C-003].
- A-02: no analysis supports the 0.1° alignment bound.
- A-03: h1 from three powers, no uncertainty, mode-profile factor omitted.
- B-04: fit giving 2 MHz not shown; the −7 dBm line is asymmetric.
- C-01, C-03: 80 versus 87 MHz; 4 versus 3.5-3.75 MHz.
- C-04: the flattening seen in Fig. 3e closes part of the angle gap; power dependence not shown (under I-3).
- E-05: the reversal radius does not separate edge pinning from confinement by the internal field.
- F-02: material and mode independence is argued, not tested.
- Cosmetic, no claim id: in Fig. 1e the upper-axis label "30°" sits at 1.00 GHz, where the axis's own 10° and 15° positions imply about 18°. Ref. 41 reads "edited by A. Physics"; ref. 32 repeats ref. 24.
- The arXiv abstract and PDF abstract differ slightly in wording ("static stray field" against "change of the static stray field").

## 6. References

Supports: refs 8 (α), 37 (model, abstract). Supports in part: 18, 22, 23 (about 2°, not "far" above 1°), 26, 34. Could not access (for the point at issue): 20 (no comparison number found in the preprint), 24/32 (abstract only; radius differs). Ref. 20 carries an erratum that was not read. Refs 21 (abstract only) and 33 (not reached).

## 7. Methods

Sound: two-tone readout checked by ESR fits; static-field characterisation; a standard WKB construction. Gaps: bias-field calibration; power series and uncertainties; noise floor; quantitative map agreement; stand-off and resolution; data only on request.

## 8. What would settle the open questions

1. Field reading for every run and the fields and script behind the model markers (smallest set for I-1).
2. Power series for several modes, with fitted position, width and amplitude, down to the noise floor (I-2, I-4).
3. Radial profile at two powers, or micromagnetics, to reconcile the angle estimates (I-3).
4. Radial averages against predictions in µT (I-5).
5. Stand-off, and a resolution test (I-6).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: detection down to θ ≈ 1° | established in part |
| C-05: two shifts quantify θ | established in part |
| D-01: quantized modes resolved | established |
| D-02: linear spectrum, 2 MHz HWHM | established in part |
| D-04: parameter-free agreement with model | established in part |
| E-03: profiles mapped with quantitative agreement | established in part (qualitative agreement only) |
| F-01: generic scheme, atomic-probe resolution | established in part |
| F-03: quantitative MHz-resolution probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Disk dimensions, prior characterisation | 1 | Partially Supported | Minor | Medium |
| A-02 | Field aligned within 0.1° | 2 | Unsupported | Minor | Medium |
| A-03 | h1 = 2.4 µT calibration | 2 | Partially Supported | Minor | Medium |
| A-04 | Bias field 0.185 T | 1 | Contradicted | Major | High |
| A-05 | Rigid ESR shift | 1 | Supported | none | High |
| B-01 | Duffing fit | 1 | Supported | none | Medium |
| B-02 | Kerr is leading nonlinearity | 1 | Supported | none | Medium |
| B-03 | Line seen at −7 dBm | 2 | Supported | none | High |
| B-04 | 2 MHz Lorentzian width | 2 | Partially Supported | Minor | Medium |
| B-05 | Detection to 1° | 2 | Partially Supported | Major | Medium |
| B-06 | Far below earlier values | 2 | Unsupported | Major | Medium |
| C-01 | θ0 = 14° from Kerr | 2 | Partially Supported | Minor | High |
| C-02 | Eq. (1) coefficient | 1 | Supported | none | High |
| C-03 | 4 MHz, 10°, 30% | 2 | Partially Supported | Minor | High |
| C-04 | Discrepancy explanation | 2 | Partially Supported | Minor | Medium |
| C-05 | Shifts quantify θ | 2 | Partially Supported | Major | High |
| D-01 | Modes resolved | 2 | Supported | none | High |
| D-02 | Linear spectrum, 2 MHz | 2 | Partially Supported | Major | Medium |
| D-03 | Only l = 0 modes | 1 | Supported | none | Medium |
| D-04 | Parameter-free agreement | 2 | Partially Supported | Major | High |
| D-05 | Translation and compression | 1 | Supported | none | Medium |
| E-01 | Static field vs position | 1 | Supported | none | High |
| E-02 | Jump independent of position | 1 | Supported | none | High |
| E-03 | Profiles, quantitative agreement | 2 | Partially Supported | Major | Medium |
| E-04 | Reversal at 0.7 R | 2 | Supported | none | Medium |
| E-05 | Compatible with pinning | 2 | Partially Supported | Minor | Medium |
| F-01 | Atomic-probe resolution | 2 | Partially Supported | Major | High |
| F-02 | Material/mode independent | 2 | Partially Supported | Minor | High |
| F-03 | Quantitative MHz probe | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McCullian 2025 (ref. 23) | full_text | confirmed |
| C-002 | van der Sar 2015 (ref. 20) | full_text | confirmed |
| C-003 | Charbois 2002 (refs 24, 32) | abstract | confirmed |
| C-004 | Rondin 2014 (ref. 2) | full_text | confirmed |
| C-005 | Du 2017 (ref. 8) | full_text | confirmed |
| C-006 | Guslienko and Slavin 2005 (ref. 34) | full_text | confirmed |
| C-007 | Lake 2022 (ref. 22) | full_text | confirmed |
| C-008 | Merbouche 2022 (ref. 21) | abstract | confirmed |
| C-009 | Wolfe 2014 (ref. 18) | full_text | confirmed |
| C-010 | Naletov 2003 (ref. 26) | abstract | confirmed |
| C-011 | Damon and Van de Vaart 1965 (ref. 37) | abstract | confirmed |

## Appendix C: Limits of this review

- Preprints, not published versions, were read for C-001, C-002, C-004 to C-007 and C-009; the finding on B-06 rests on a preprint figure read by eye.
- The radial profiles behind E-03 are the review's own reading of the colour maps; nonlinearity of the phase-to-field conversion could not be checked.
- Ref. 32's linewidth statement (B-04) could not be checked: full text not reached.
- Charbois 2002, Damon 1965, Naletov 2003 and Merbouche 2022 only as abstracts. Refs 12-17, 19, 29, 33, 35, 36 and others were checked as records only.
- Raw data are not available; values were read from figures and embedded raster images.
- The WKB and stray-field calculations are the review's own; they reproduce several printed numbers but were not compared with the authors' code.
- The heating estimate uses material constants not checked against a source.
- No human has checked this review.
