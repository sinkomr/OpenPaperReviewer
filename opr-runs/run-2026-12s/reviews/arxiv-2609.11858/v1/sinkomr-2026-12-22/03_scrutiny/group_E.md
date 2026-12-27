# Group E: Delay profiles and dephasing

Recalculation used here: the five Fig. 4a curves are vector paths in the PDF (about 1500 points each); we extracted them, rescaled each to 0-1 on the 0-200 fs axis, and recomputed moments and fits.

### E-01: shift to earlier delay with order

**Claim (verbatim).** "as the harmonic order increases, the emission progressively shifts towards earlier cycles within the 3.5 µm driving pulse" (p. 4)

**Internal evidence.** Gaussian-plus-constant fits give centers 102.5, 94.5, 88.5, 81.0, 77.5 fs for H4-H12: monotonic, H4 minus H12 = 25 fs, matching the quoted "~ 22 fs" from the stars. The axis is the delay between the two colors, so it is a cross-correlation position, not a direct emission time. Whether all orders were recorded in one scan, and how delay zero was set, is not stated.

**Literature.** Not needed.

**Alternatives.** Drift of the interferometer zero between grating settings would shift orders if scanned separately; H12 (near 292 nm) does not appear in Fig. S1.

**Standard practice.** State acquisition order, repeat scans, uncertainties (P-3, P-9).

**Strongest reading.** As written, for the cross-correlation envelope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Envelope centers move monotonically by about 25 fs.

### E-02: skewness values

**Check.** Recomputed from the Fig. 4a curves: 0.0049, 0.025, 0.065, 0.152, 0.254 against the quoted 0.0045, 0.025, 0.065, 0.155, 0.261.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The five values are reproduced from the plotted curves.

### E-03: skew shows concentration toward early times

**Claim (verbatim).** "The progressively positive skewness of the higher orders indicates that their emission becomes increasingly concentrated toward the earlier, lower-doublon-holon-population portion of the pulse." (p. 4)

**Internal evidence.** The moments are taken over a fixed 0-200 fs window. As the peak moves from about 100 to 77 fs, less of the early wing and more of the late wing lies inside the window, which alone makes the third moment positive. Two tests on the same curves: (1) restricted to a window symmetric about each curve's fitted center, the skewness is 0.01, 0.00, -0.01, -0.01, 0.01 for H4-H12 (-0.05 to 0.07 with smoothed-maximum centers), with no trend; (2) a symmetric Gaussian plus constant fitted to each curve and sampled on 0-200 fs has skewness -0.01, 0.03, 0.07, 0.17, 0.28, close to the reported values. The trend is therefore accounted for by the window position, without any change of shape. H12 and H10 also start at about 0.10 to 0.15 at 0 fs, showing the early wing is cut.

**Literature.** Not needed.

**Alternatives.** The shift itself (E-01) is real in the data; it is what the skewness restates.

**Standard practice.** Test a shape statistic against window choice (P-6).

**Strongest reading.** The profiles move earlier; their shape is close to symmetric within each window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a curves; SI I.E definition
- **Would settle it:** scans extending well beyond both wings.
- **Summary:** The profiles do move earlier (E-01), but the skewness trend comes from the finite delay window around nearly symmetric profiles, so it shows nothing further.

### E-04: order-dependent dephasing shown

**Claim (verbatim).** "We further show a harmonic order-dependent dephasing" (Abstract)

**Internal evidence.** No dephasing time or rate, and no carrier density, is measured. The evidence is the earlier delay of higher orders (E-01) and the skewness (E-03, which reflects the delay window). Each trace is normalized, so suppression late in the pulse cannot be distinguished from enhancement early: relative to H4, H12 is higher before about 80 fs as well as lower after it (Fig. S3). No intensity or pre-excitation dependence is shown.

**Literature.** Excitation-density-dependent, excursion-time-dependent decoherence has been shown in a monolayer semiconductor by adding photocarriers and measuring the yield loss [C-009]; photodoping changes solid harmonics [C-010]. These show the mechanism is plausible and how it is tested; neither concerns a Mott insulator.

**Alternatives.** (a) Order-dependent nonlinear response of the fundamental and two-color overlap; (b) timing offsets between scans; (c) transient changes of reflectivity or absorption that reabsorb the ultraviolet orders late in the pulse; (d) gap reduction or Mott melting by accumulated carriers, which moves the yield in time without dephasing [C-015]. None is excluded by a measurement.

**Standard practice.** Vary the carrier density and extract a rate (P-13).

**Strongest reading.** Higher even orders peak at earlier two-color delay. Dephasing is a plausible hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4, Fig. S3; C-009
- **Would settle it:** the order-dependent shift against fundamental intensity, or with a controlled pre-pump.
- **Summary:** A timing shift is observed; its attribution to dephasing is not tested.

### E-05: excursion distance explains dephasing

**Claim (verbatim).** "which can be understood through different doublon-holon excursion distance associated with each harmonic." (Abstract)

**Internal evidence.** The model does give larger separation for higher order (C-05), but contains no scattering or dephasing; the SI says so.

**Literature.** Distance- or excursion-time-dependent dephasing is an established idea [C-008], [C-009].

**Alternatives.** Those of E-04; excursion time and recombination energy also increase with order and are not separated from distance.

**Standard practice.** Show that the measured suppression scales with calculated excursion (P-13).

**Strongest reading.** Higher orders have longer excursions, so distance-dependent dephasing would act more on them, if dephasing is the cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Fig. 3c; SI II; C-008
- **Would settle it:** an intensity or density series compared with a model that includes distance-dependent dephasing.
- **Summary:** The distance ordering holds in the model; its role in the observed shift is a hypothesis.

### E-06: dephasing length of 0.5 sites

**Claim (verbatim).** "We thus conclude that under experimental conditions, electronic dephasing becomes important on a length scale of ~ 0.5 lattice sites, limited by scattering from back-ground doublon-holon pairs." (p. 5)

**Internal evidence.** 0.5 a is the spacing in calculated x_max between neighboring even orders (Eqs. S15-S17: 0.62, 0.45, 0.40). No measured suppression enters. The same procedure with harmonics spaced differently would give a different "length". At 0.21 V/A the spacings are 0.99, 0.81, 0.80 a.

**Literature.** A coherence length of about five sites was inferred for amorphous silicon from modelling [C-011]; a different system, shown only for scale.

**Alternatives.** The value is set by harmonic spacing and field, not by scattering.

**Standard practice.** Fit yield against excursion length to get a decay length (P-2, P-13).

**Strongest reading.** Adjacent even orders differ by about 0.4 to 1 site in calculated excursion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Eqs. S14-S17
- **Would settle it:** a measured density-dependent suppression fitted to exp(-x/L).
- **Summary:** The number is the model's order spacing, not a measured dephasing length.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
