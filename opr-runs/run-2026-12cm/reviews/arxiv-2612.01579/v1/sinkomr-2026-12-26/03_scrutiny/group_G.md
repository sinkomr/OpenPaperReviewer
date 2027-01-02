# Group G: FTIR and CO2

### G-01: FTIR band assignments

**Claim (verbatim).** "C-OH at 1284 cm-1 and C-O group band at 1225 cm-1 were also identified." (Sec. 4, p. 12; Fig. 8)

**Internal evidence.** The sentence also lists C-H, C=O and C=C bands. Fig. 8 has no ordinate or transmittance/absorbance label. The untreated trace has dips near 1640, 1280 and 1070 cm-1; the 400 and 420 °C traces have a dip near 1350 cm-1 and a maximum, not a dip, near the C=O position.

**Literature.** Usual GO assignments, not checked against a source here.

**Alternatives.** Water bending near 1630 cm-1; baseline slope.

**Standard practice.** Labelled axis, background and mode (P-10).

**Strongest reading.** The untreated sample shows bands typical of oxygenated carbon.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Spectra with axis, mode and background stated, and a bare-TiO2 reference.
- **Summary:** Features exist in that region, but per-sample assignments cannot be checked from the figure.

### G-02: Ti-OH shows GO-TiO2 interaction

**Claim (verbatim).** "correspond to stretching vibrations of OH groups attached to titanium atoms (Ti-OH) [36], confirming an interaction between GO and TiO2." (Sec. 4, p. 12; Fig. 8)

**Internal evidence.** The broad 2800 to 3700 cm-1 envelope cannot separate Ti-OH from water and C-OH, and no bare-TiO2 spectrum is shown.

**Literature.** [36] was confirmed only as a record [C-011].

**Alternatives.** Adsorbed water; hydroxyls of GO or of TiO2 alone.

**Standard practice.** Controls with GO alone and TiO2 alone (P-3).

**Strongest reading.** Hydroxyl species are present in some samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** A Ti-O-C signature by XPS, with single-component controls.
- **Summary:** An O-H stretch envelope cannot by itself show GO-TiO2 bonding.

### G-03: separate FTIR spectra per temperature

**Claim (verbatim).** "FTIR spectrums to the TiO2NTs/rGO as a function of the temperatures." (Fig. 8 caption, p. 13)

**Internal evidence.** Fig. 8 is stored as vector paths. After one constant vertical offset, the traces labelled 400 and 420 °C agree to within 0.003 pt over the whole 3800 to 1000 cm-1 range, noise included, on traces that span about 30 pt (figures/fig8_400_420.png). The closest of the other pairs differ by 5 pt or more.

**Literature.** None needed.

**Alternatives.** Two independent measurements do not share noise. One trace appears to be plotted twice; which label is right cannot be told from the paper.

**Standard practice.** Separate data for separate samples (P-6).

**Strongest reading.** Fig. 8 holds at most four distinct spectra, not five.

![Overlay of the 400 and 420 °C FTIR traces](../figures/fig8_400_420.png)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, 400 and 420 °C traces
- **Would settle it:** The raw FTIR files for the 400 and 420 °C samples.
- **Summary:** The 400 and 420 °C traces coincide point for point after a vertical shift.

### G-04: reduction of functional groups

**Claim (verbatim).** "the characterizations demonstrated the satisfactory formation of a reduction of functional groups" (Abstract)

**Internal evidence.** The deep O-H envelope of the untreated trace is absent at 450 and 500 °C. The 400 and 420 °C traces are one dataset (G-03). No ordinate or intensity normalization is given.

**Literature.** Thermal treatment of GO near these temperatures reduces it; not measured quantitatively here.

**Alternatives.** Water loss alone removes much O-H intensity.

**Standard practice.** XPS or normalized FTIR (P-2, P-10).

**Strongest reading.** Annealing removes a large O-H signal, and Raman disorder indicators drop at 420 °C and above.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5b, 8
- **Would settle it:** XPS C/O for each sample.
- **Summary:** Untreated and high-temperature samples differ, but a progressive, quantified reduction is not shown.

### G-05: OH decrease of 25 points

**Claim (verbatim).** "The most evident decrease was observed in the -OH band decreasing by ~ 25 p.p. due to a reduction of GO to rGO [37]." (Sec. 4, p. 13)

**Internal evidence.** Fig. 8 has no percentage scale, and the two temperatures compared are not named.

**Literature.** The part of [37] read discusses red-shifted absorption on reduction; no FTIR O-H quantification was found in it [C-006].

**Alternatives.** Loss of adsorbed water.

**Standard practice.** State band integration and normalization (P-4).

**Strongest reading.** The O-H feature weakens at high temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** The integrated band areas and normalization.
- **Summary:** The percentage cannot be derived from an unlabelled axis and no method is given.

### G-06: CO2 explains D* anomaly

**Claim (verbatim).** "the anomalous behavior could be due to the absorption of CO2 observed in the FTIR spectra" (Sec. 4, p. 12)

**Internal evidence.** The dip near 2350 cm-1 is absent from the untreated trace and present in all annealed ones. D* positions scatter (1139 to 1186 cm-1) for a very weak component.

**Literature.** [28], read as abstract only, ties D*/G intensity to C/O and gives no position there [C-005].

**Alternatives.** Atmospheric CO2 left after background subtraction (from recollection, the gas absorbs near 2350 cm-1); fit uncertainty of a weak peak.

**Standard practice.** Purged or evacuated measurement and D* uncertainty (P-2, P-10).

**Strongest reading.** D* fit positions differ between samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Table 1
- **Would settle it:** FTIR with purge and fresh background, and D* uncertainties.
- **Summary:** No test links a 2350 cm-1 dip to D* positions.

## Group G summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-03, G-04
- Registry changes made in this phase: none
