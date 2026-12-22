# Phase 3: Group B, Structure, uniformity and stability

### B-01: Inch-scale uniform monolayer

**Check.** Fig. 1d shows a piece about 1.15 in wide, Fig. 1h ten overlapping spectra across it, Fig. 1i-j and ED Fig. 5 a 20 um map. This supports a continuous monolayer-like film at the sampled places; coverage between the spots is inferred from uniform colour.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, h-j
- **Summary:** Photo, ten Raman spots and a map support uniformity on an inch-scale piece.

### B-02: Monolayer thickness

**Check.** Cross-section STEM, one AFM step of 0.87 nm and the absence of a shear mode agree on one layer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 1g, 2c
- **Summary:** Three independent methods agree.

### B-03: 1H lattice

**Check.** Fig. 2a shows a hexagonal lattice with 0.34 nm spacing in one line profile, consistent with 2H/1H NbSe2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Image and profile match the known lattice.

### B-04: SAED lattice constants

**Claim (verbatim).** "|a| = 3.34 Å |b| = 2.39 Å" (Fig. 2b)

**Internal evidence.** Fig. 2b prints |a| = 3.34 A and |b| = 2.39 A. Re-measured from the figure (spot radii 227.4 and 163.0 px, scale bar 94 px for 2 nm^-1) gives 2.39 and 3.33 A, so the printed values follow the image scale. Their ratio, 1.395, matches 3.44/2.46 = 1.398. Both are about 3% below the usual 2.46 and 3.44 A, pointing to camera-length calibration.

**Literature.** The graphene carbon-carbon distance is 1.42 A [C-014], so a = 1.42 x 1.732 = 2.46 A.

**Alternatives.** A real 3% compressive strain of free-standing graphene and NbSe2 by the same fraction is implausible, and it would oppose the tensile strain claimed on p. 9.

**Standard practice.** Calibrate the camera length with a standard (P-3).

**Strongest reading.** The ratio of the two lattice constants is right; the absolute values are about 3% low.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b and p. 9; C-014
- **Would settle it:** Recalibrate SAED with a standard and requote both constants.
- **Summary:** Printed graphene constant is 3% below 2.46 A; the scale appears miscalibrated.

### B-05: Se 3d binding energies

**Claim (verbatim).** "Peaks at 53.2 eV and 54.2 eV correspond to Se 3d₅/₂ and 3d₃/₂ binding energies" (ED Fig. 5f caption)

**Internal evidence.** In ED Fig. 5f the Se 3d maxima sit near 53.9 and 54.7 eV (read ±0.15 eV); the caption gives 53.2 and 54.2 eV.

**Literature.** Not needed.

**Alternatives.** Caption typo or uncorrected charge referencing in one of the two.

**Standard practice.** Fit components and quote them consistently (P-10).

**Strongest reading.** Se 3d doublet near 54-55 eV as plotted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 5f
- **Would settle it:** Fitted peak positions from the raw XPS data.
- **Summary:** Caption values differ from the plotted peaks by 0.5-0.7 eV.

### B-06: Grain size above 1 µm

**Claim (verbatim).** "The grain size of 1L-NbSe2 is > 1 µm, much better crystallinity than other materials such as NbN, NbTiN, TiN, granular aluminum (gr-Al)." (p. 13, Fig. 4i)

**Internal evidence.** The text says the measured flake size in partly grown NbSe2 is about 1 um, and that grains can be much larger only if stitching is seamless. Fig. 4i nevertheless plots this work above 1000 nm as a data point.

**Literature.** Grain sizes of the comparison films were not checked. Supplementary Fig. 1 was not available.

**Alternatives.** Misaligned or antiphase (60 degree rotated) domains on graphene would give grain boundaries at about 1 um spacing while SAED still shows one hexagon set, since 1H NbSe2 twins are hard to see in SAED.

**Standard practice.** Dark-field TEM or a grain map across merged regions (P-7).

**Strongest reading.** Aligned domains of about 1 um; merged grain size unknown. Minor because p. 13 and p. 18 state the 1 um measurement and the seamless-stitching assumption, and 1 um still far exceeds the nm-scale grains compared against.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13 and Fig. 4i; paper: p. 18
- **Would settle it:** Dark-field TEM or second-harmonic mapping of a continuous film to measure domain and boundary spacing.
- **Summary:** The measured size is about 1 um; larger grains are an assumption plotted as data.

### B-07: Enhanced ambient stability

**Claim (verbatim).** "with greatly enhanced ambient stability" (Abstract)

**Internal evidence.** ED Fig. 6d shows stable Raman spectra of graphene/NbSe2 over 14 days in air. Exposed NbSe2 after hBN removal is damaged by the laser (ED Fig. 2), which is photo-oxidation, not ambient ageing. How the 'oxidized' sample was made is not stated.

**Literature.** Air sensitivity of thin NbSe2 and protection by encapsulation are established [C-004]; the confinement study reports 60 days of Raman stability [C-006].

**Alternatives.** Raman can persist with partial oxidation at edges or pinholes.

**Standard practice.** An unencapsulated monolayer aged alongside, and transport before and after ageing, would strengthen it (P-4).

**Strongest reading.** The covered film keeps its Raman signature for two weeks in air.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6d; C-004
- **Summary:** Raman stays unchanged for 14 days under the cover.

### B-08: Device fabrication in air

**Claim (verbatim).** "thereby device fabrication in air, owing to the inherent protection provided by the pre-formed encapsulating layer" (Abstract)

**Internal evidence.** Methods: transfer detaches the film and is done in an N2 box because the bottom face becomes exposed (p. 19); devices with metal deposition needed an added monolayer MoS2 protection layer (p. 21). Patterning was in ambient. Edge etching exposes NbSe2 before Al deposition without ion milling.

**Literature.** No external source needed.

**Alternatives.** Superconductivity after processing may owe to the extra MoS2 layer and inert transfer as much as to the growth cover.

**Standard practice.** Compare devices with and without each protection (Supplementary Fig. 7, not available) (P-8).

**Strongest reading.** Lithography steps can be done in air; transfer used inert gas and metal deposition an extra protective layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods pp. 19 and 21
- **Would settle it:** Devices made wholly in air without MoS2, with Tc and contact data, or a narrower abstract statement.
- **Summary:** Transfer needed an inert box and metal deposition an added MoS2 layer.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-07
- Registry changes made in this phase: none
