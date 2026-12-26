## Group D: Flat-band manifold

### D-01: Three nearly flat bands

**Claim (verbatim).** "we observe a new manifold of three nearly flat bands (Fig. 3a)" (p.3)

**Internal evidence.** The raw spectrum in Fig. 3a shows three broad, weakly dispersing intensity features near −0.13, −0.3 and −0.45 eV; the momentum-integrated EDC has a maximum or shoulder at each, and the extracted positions vary by a few tens of meV for |k| ≲ 0.08 Å⁻¹ (ED Fig. 7i). The features are about 0.1 eV wide and the third is weak. The data appear to be the high-field data of D1 (Fig. 3c).

**Literature.** A later, independent preprint on K-dosed 17-layer graphene reports a new low-dispersion band from interlayer-hybridized states (abstract only) [C-009].

**Alternatives.** Momentum-independent weight from disorder scattering at high alkali coverage would also look flat. It is not separated by a measurement; the three distinct energies make it less likely as the whole explanation.

**Standard practice.** Second device or dose series, second photon energy, fitted dispersions (P-6, P-11).

**Strongest reading.** As written: three nearly flat features are visible. Their match to calculated bands is a separate claim (D-03). One device and no independent exclusion of disorder-scattered weight limit confidence but do not undo the observation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; ED Fig. 7i
- **Summary:** Three broad, nearly level features are visible in the spectrum and EDC of one device.

### D-02: Bandwidths

**Claim (verbatim).** "with estimated bandwidths of approximately 43, 19, and 27 meV." (p.3)

**Internal evidence.** The values are the range between the highest and lowest band energy within a stated momentum window (ED Fig. 7 caption). Two are below the 40 meV resolution of this data set; that is possible for peak positions but needs the peak-finding procedure and an error, neither given. The dashed lines in Fig. 3a measure about 44, 24 and 30 meV (±4), close to the quoted values.

**Literature.** Not needed.

**Alternatives.** Momentum window and peak-finding choices set the value.

**Standard practice.** Uncertainty and stated window (P-2, P-3).

**Strongest reading.** Peak positions vary by a few tens of meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Methods p.7
- **Would settle it:** fitted positions with errors.
- **Summary:** Orders of magnitude hold; no uncertainty or peak-finding procedure is given.

### D-03: Calculation reproduces the features

**Claim (verbatim).** "These features are qualitatively reproduced by the calculated band structure (Fig. 3b)." (p.3; the overlay is in Fig. 3a)

**Internal evidence.** In the Fig. 3a overlay the lower two rows of points follow calculated curves approximately. The uppermost row lies at about −0.13 eV near K, between calculated curves at about −0.08 and −0.22 eV (±0.01); no curve runs there.

**Literature.** γ3 = γ4 = 0.161 eV in the model (Eq. 2); a standard rhombohedral set has γ3 = −0.29 and γ4 = −0.14 eV [C-006].

**Alternatives.** Screening, a different U0, or k_z/matrix effects could move the curves; none is shown.

**Standard practice.** A simulated spectrum with resolution and layer weighting, compared quantitatively (P-16, P-17).

**Strongest reading.** Two of the three features have nearby calculated bands. The paper claims only qualitative reproduction, but for the uppermost, strongest feature there is no calculated band at its energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** a simulated ARPES intensity from a self-consistent model showing a flat feature at −0.12 eV.
- **Summary:** The uppermost flat feature has no calculated band where it is measured.

### D-04: γ1 = 0 removes the manifold

**Check.** With γ1 = 0 the layers' Dirac cones only shift and cross, as Fig. 3a (right) shows; this follows from Eqs. 5 and 6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows directly from the model.

### D-05: Layer-distributed weight

**Check.** Fig. 3b and ED Fig. 7j show calculated weight on several layers; this is a model result, not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown by the stated calculation.

### D-06: New regime only at strong fields

**Claim (verbatim).** "These results identify a new layer-hybridized flat-band regime that emerge only at strong displacement fields." (p.4)

**Internal evidence.** The model puts the hybridization at 6U0 of order γ1 to 2γ1 (Fig. 3d, ED Fig. 5). Measurements cover 0 to 3.2 V/nm on D3 and about 5.7 to 6.4 V/nm on D1, with nothing between. The V/nm values are uncalibrated (A-05).

**Literature.** See D-01.

**Alternatives.** Device-to-device differences between D3 and D1.

**Standard practice.** One device followed continuously through the transition (P-11).

**Strongest reading.** In the model the regime needs a large potential difference; data exist on both sides of an unmeasured interval.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; ED Fig. 5
- **Would settle it:** a continuous dose series on one device.
- **Summary:** The onset is from the model; the data skip the transition and the field scale is uncalibrated.

### D-07: Evolution agrees with calculation

**Claim (verbatim).** "the experimentally observed evolution of the valence-band branches with increasing displacement field and its agreement with calculations (Fig. 3c)." (p.4)

**Internal evidence.** The D of each dose is assigned by matching its spectrum to the calculation (Methods p.7), so agreement along the D axis is partly built in. The left panels are second-derivative maps from two devices with a gap between 3.2 and 5.7 V/nm; branches are hard to follow above the first two.

**Literature.** Not needed.

**Alternatives.** Any monotonic model could be aligned this way for the features used in the fit.

**Standard practice.** Fit U0 on some features and test on others (P-17).

**Strongest reading.** Branches move to higher binding energy with dose, as the model does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Methods p.7
- **Would settle it:** field values obtained independently of the band comparison.
- **Summary:** The field axis was fitted to the calculation it is then compared with.

### D-08: Gap comparison captures flatness

**Claim (verbatim).** "As the displacement field increases, the two gaps first diverge and then become comparable again, capturing the loss and reemergence of band flatness (Fig. 3d)." (p.4)

**Internal evidence.** Δ1 and Δ2 are conduction–valence separations at two momenta (Eq. 17). Δ1 = Δ2 does not imply flat bands: two bands dispersing in parallel give it too.

**Literature.** Not needed.

**Alternatives.** Compute bandwidths directly.

**Standard practice.** Bandwidth over a stated momentum window.

**Strongest reading.** A two-point heuristic that tracks flatness in the cases drawn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 17, 18; Fig. 3d
- **Would settle it:** calculated bandwidth of each band against U0.
- **Summary:** The criterion is a heuristic, not a measure of bandwidth.

### D-09: Different mechanism from surface flat bands

**Check.** In the model the flat features come from surface–dimer avoided crossings and vanish at γ1 = 0 (D-04, D-05), unlike the zero-field surface bands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A consistent model-level distinction.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
