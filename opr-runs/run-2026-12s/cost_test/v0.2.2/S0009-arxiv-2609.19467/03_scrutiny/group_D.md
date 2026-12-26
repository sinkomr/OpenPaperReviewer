# Group D: X-ray photoelectron spectroscopy

### D-01: Oxygen within one minute

**Check.** Fig. 3a shows an O 1s peak at ≈530 eV at 1 min whose height is many times the noise, with a shoulder near 532 eV. The exposure protocol (vent, transfer, timing, humidity, whether one sample or several) is not described, so "1 minute" is the paper's statement and not something the data can fix. The statement is an observation on one sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A strong O 1s peak is plain at 1 min; the exposure protocol is undocumented.

### D-02: Changes in Mn 2p₃/₂

**Check.** Fig. 3b: the 0 min spectrum has a satellite at ≈645 eV that is gone at 1 min, and the main envelope moves from ≈640 to ≈641 eV by 10 days (±0.3 eV; offset, unnormalized traces). The shift is described as a chemical shift. The energy scale is not stated to be referenced for the oxide-covered samples (P-27), and the Te 3d₅/₂ maximum shifts by a similar ≈0.8 eV (Fig. 3c); this is not necessarily charging, but the paper does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The satellite loss and shift are in Fig. 3b; the energy-scale referencing is not described.

### D-03: Heavy oxidation within one minute

**Check.** At 1 min the O 1s peak is strong (Fig. 3a), the Mn 2p satellite is gone (Fig. 3b), and the Te 3d₅/₂ peak height has fallen to ≈0.54 of its 0 min value (Fig. 3c; 0.53–0.55 by pixel measurement of a 300 dpi crop). Treating the fall as attenuation with an assumed inelastic mean free path λ ≈ 2 nm (recalled magnitude for ≈900 eV electrons in a telluride, range 1.5–2.5 nm; not looked up) and normal emission, d = −λ ln(0.54) = 0.62 λ ≈ 1.2 nm (0.9–1.5 nm), so about a nanometre of overlayer within a minute. "Heavily" is relative, but the data support rapid, substantial surface oxidation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Oxygen, satellite loss and a ≈45 % Te drop within 1 min indicate about a nanometre of oxide.

### D-04: Mn–Te bonds broken within a minute

**Internal evidence.** The inference is from the Mn 2p satellite, which the paper assigns to Te→Mn charge transfer (refs. [39]–[43]). Its loss shows that the Mn environment changes within 1 min. On the Te side, the 1 min Te 3d₅/₂ peak is still centred near 572.45 eV (pristine 572.2 eV), is attenuated to ≈0.54, and has a shoulder on the high-energy side; the position of the maximum reaches the Te⁰ arrow only after days (≈572.55 eV at 1 hour; ≈573.0 eV at 10 days, ±0.1 eV). So the direct evidence for Te leaving Mn bonds builds up later than a minute.

**Alternatives.** Replacement of the Mn ligand shell by oxygen at the surface layer without Te segregation.

**Strongest reading.** Within 1 min the Mn environment changes; progressive conversion of Te²⁻ to a higher-energy Te state follows over hours and days.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c, pp. 6–7
- **Would settle it:** Component fits of Te 3d at 1 min, 10 min and 1 hour with referencing.
- **Summary:** Mn oxidation at 1 min is shown; Te-side evidence for bond breaking grows later.

### D-05: Mn area constant, Te area drops

**Internal evidence.** Te 3d₅/₂ peak heights fall to ≈0.54 (1 min), ≈0.37 (1 hour) and ≈0.25 (10 days) of the pristine value (±0.03; heights above the local baseline measured in pixels, not areas); the peak also broadens, so area falls less than height. The Mn 2p traces are offset and not normalized, and their areas cannot be compared by eye. The paper itself says quantitative area analysis "is beyond the scope of this study", yet states "no apparent drop in Mn 2p₃/₂ peak area" and "a substantial drop" in Te area.

**Strongest reading.** The Te 3d₅/₂ peak height falls by a factor of ≈5 over 10 days; the Mn statement is not shown quantitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c, p. 7
- **Would settle it:** Fitted peak areas for Mn 2p and Te 3d with sensitivity factors, for each exposure.
- **Summary:** The Te drop is shown by heights; the Mn constancy is asserted.

### D-06: The ≈573.0 eV component is elemental Te

**Internal evidence.** The Te 3d₅/₂ maximum moves from ≈572.2 eV (0 min) through ≈572.45 and ≈572.55 eV to ≈573.0 eV (10 days), with asymmetric broadening on the high-energy side; Fig. S4 puts the Te/GaAs reference at ≈573.0 eV. No component fit is shown, so the Te⁰ share is not quantified. The energy scale is not said to be referenced, and the Mn 2p envelope moves by a similar amount over the same series (D-02), so a common shift (charging or band bending) is not excluded. The reference film was measured separately and its air exposure is not stated.

**Literature.** Ref. [48] reports a Te–O doublet near 575.4 eV on air-exposed MnTe films [C-003]; the window of Fig. 3c extends to 576 eV and shows no feature there, which argues against a Te–O component. Ref. [32] finds MnTe₂ layers, not elemental Te, below the oxide [C-002]; the paper does not give the Te 3d position expected for Te in MnTe₂ or other Te-rich states, so a state between 572.2 and 573.0 eV is not separated from Te⁰.

**Alternatives.** Charging or band bending; Te in a Te-rich telluride (e.g. MnTe₂, as found in [32]); disordered Te.

**Strongest reading.** A Te 3d₅/₂ component ≈0.8 eV above Te²⁻, at the position of a Te/GaAs film, grows with exposure and dominates after 10 days; its assignment to elemental Te is plausible and not unique.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. S4, pp. 6–7; C-002; C-003
- **Would settle it:** Referenced spectra (C 1s or Au 4f) with fitted Te 3d components, and a Te 3d spectrum of MnTe₂ as a comparison.
- **Summary:** A higher-energy Te state grows and matches the Te film, but referencing and fits are absent and MnTe₂ is not excluded.

### D-07: Te intensity loss is attenuation by the oxide

**Internal evidence.** With the same attenuation model (λ ≈ 2 nm, range 1.5–2.5 nm; normal emission), the peak-height ratios give d = 0.62 λ ≈ 1.2 nm (1 min), 1.0 λ ≈ 2.0 nm (1 hour) and 1.4 λ ≈ 2.7 nm (10 days), range 2.1–3.4 nm for the last. STEM after weeks gives a 3–5 nm MnOₓ layer (Fig. 4). The order of magnitude agrees. Because the heights overstate the loss when the peak broadens, the true thicknesses are slightly smaller. EDS shows Te confined to the film (Fig. 4c), which argues against Te loss by desorption.

**Alternatives.** Te loss by volatile species, or conversion of Te to a deeper Te-rich layer, would also reduce intensity but would show in the EDS Te profile, where the interior value does not fall.

**Strongest reading.** The Te 3d loss is consistent in magnitude with a 1–3 nm oxide overlayer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 4
- **Summary:** The Te attenuation implies a 1–3 nm overlayer, consistent with the 3–5 nm seen by STEM-EDS after weeks.

### D-08: No oxidation in UHV storage

**Check.** "Data not shown." No spectrum of UHV-stored samples is given. The statement is expected on general grounds but cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** XPS of the same film after weeks in UHV, shown beside Fig. 3.
- **Summary:** The UHV-storage measurement is not shown.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06 (E-04, F-01, F-03), D-07 (F-03)
- Registry changes made in this phase: D-06 and E-04 changed from headline yes to no (the abstract's XPS and STEM sentences are D-03, D-04, E-02; D-06 and E-04 are main-text evidence for F-01, which carries the headline)
