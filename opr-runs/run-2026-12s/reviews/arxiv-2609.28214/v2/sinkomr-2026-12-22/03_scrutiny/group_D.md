# Group D: Mechanism and comparisons

### D-01: E×Ė fits better than Q×Q̇

**Claim (verbatim).** "If we construct fits of the optical signal using both of these models, we find that the IFE model produces better agreement with our data than the DM model" (p.9, Fig. 4a)

**Internal evidence.** Fig. 4a: the E×Ė curve, with free timing and amplitude, follows the data including a sign change; the Q×Q̇ curves are later, broader and do not cross zero. The caption states free timing and amplitude only for the E×Ė fit. No residuals or goodness of fit. The Q×Q̇ curve uses oscillator parameters fitted to LCLS diffraction (B-02).

**Literature.** Biggs et al. (preprint) need both electronic and phononic terms in LiNbO3 [C-006].

**Alternatives.** A sum of the two terms; not tried.

**Standard practice.** Equal free parameters and a fit statistic (P-18).

**Strongest reading.** The E×Ė shape matches the optical trace better than the computed Q×Q̇ shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a and caption
- **Would settle it:** Both models and their sum fitted with the same free parameters.
- **Summary:** Visually better, without equal treatment or a statistic.

### D-02: field directly produces rotation

**Claim (verbatim).** "The driving field directly produces a rotation of the polarization state of an optical probe as well as coherent circular ionic motion." (Fig. 4 caption)

**Internal evidence.** The time dependence favours a field-following response (D-01). The rotation was not measured on the bare substrate in material seen (A-04).

**Literature.** Sellati et al. show a polarization rotation can arise from a third-order susceptibility without magnetization [C-009]; this supports a direct optical route and does not identify it.

**Alternatives.** Electronic third-order response, substrate response, a phonon admixture.

**Standard practice.** Separating by probe wavelength, field or temperature dependence (P-8, P-17).

**Strongest reading.** A predominantly drive-following rotation signal; the microscopic route is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-009
- **Would settle it:** Fits with a phonon admixture and the substrate trace.
- **Summary:** Timing favours the field, but phonon and substrate parts are not excluded.

### D-03: E² normalization

**Claim (verbatim).** "we normalize the calculated magnetic moments by the square of the peak incident circulating THz electric field" (p.10, Fig. 4b)

**Internal evidence.** Eqs. 2 and 3 scale as E² only for the same waveform. The three drives differ strongly (ED Fig. 2): for a phonon-driven moment the response depends on the spectral field near 4 THz, which SwissFEL nearly lacks, and SrTiO3 had a narrowband drive at its soft mode [C-001]. Peak E² then does not put them on a common scale. Read from Fig. 4b: the M5 and L2 points (about 1.1e-6 and 2.5e-7) sit only about 3 and 10 times below SrTiO3 (about 3e-6).

**Literature.** ErFeO3 theory value of 0.1 µN at 10 MV/cm [C-002] matches the plotted point.

**Paper's caveat.** p.10 notes different waveforms, and p.10-11 that a precise match with SrTiO3 is not expected; neither the abstract nor the p.11 conclusions rest on the ranking.

**Alternatives.** Differences in resonance, bandwidth and field inside the film account for factors far larger than 3 to 10.

**Standard practice.** Normalize by the field spectrum at the driven mode, or by the measured amplitude (P-4, P-15).

**Strongest reading.** An order-of-magnitude display that separates the classical value from the bounds; it does not rank bounds against SrTiO3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2; Fig. 4b; p.10
- **Would settle it:** Moments normalized by drive spectral weight at the mode, or simulated mode amplitudes for each drive.
- **Summary:** Peak field squared does not make drives with different spectra comparable.

### D-04: bounds far above classical value

**Check.** 3e-8 against 0.03 to 0.16 µB is six to seven orders of magnitude; it survives factor-of-few errors in both.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: abstract, Fig. 4b
- **Summary:** The ratio is robust.

### D-05: oxygen dominates the SrTiO3 soft mode

**Check.** Mankowsky et al. report oxygen at about 90% of the angular momentum in SrTiO3 [C-004] (abstract and searched passages).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The source says this.

### D-06: why another optical moment was smaller

**Check.** The arXiv version of [28] uses a Verdet constant to report a field near 11 T; it notes that the SrTiO3 rotation exceeded theory but, in a text search, mentions no magnetic susceptibility and no moment obtained with one [C-006]. The published article was not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** The passage in the published article.
- **Summary:** The preprint does not contain the statement; the published version was not read.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
