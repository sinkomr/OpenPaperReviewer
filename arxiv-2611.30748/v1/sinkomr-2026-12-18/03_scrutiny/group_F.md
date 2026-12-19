# Group F: Optical triggering

### F-01: Optical excitation reduces the turn-on voltage by about 70 %

**Claim (verbatim).** "optical excitation reduces the turn-on voltage by approximately 70%" (Abstract, p. 1)

**Internal evidence.** Fig. 4c (about 6–10 devices per box): V_BO medians about 70, 54, 32 and 17 V (± 2 V) for 0, 0.74, 6.04 and 70 µW, so the reduction relative to dark is 23, 54 and 76 % (calculation). The abstract quotes one figure with no power; about 70 % corresponds to the 70 µW point (76 ± 4 %). Fig. 4b (representative curves) shows breakover about 36 V dark and about 8 V at 70 µW, a 78 % fall; but its dark value (about 36 V) differs from the box-plot median (about 70 V), so the curves come from a device that is not typical of the box plot. No uncertainty on the percentage is given, and the laser spot size is inconsistent between Fig. 4 and Methods (F-06), so the power per area is not fixed.

**Literature.** None needed for a measured reduction.

**Alternatives.** Heating by the absorbed laser power (see F-02) is an ordinary explanation but would not change the size of the measured reduction; it concerns the mechanism.

**Standard practice.** A percentage with its condition and uncertainty (P-3, P-20).

**Strongest reading.** At 70 µW (532 nm) the median V_BO falls by 76 ± 4 %, at lower powers by 23–54 %. That matches "approximately 70 %" at the highest power.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** V_BO falls by about 76 % at 70 µW (23–54 % at lower powers); the abstract gives no power.

### F-02: Avalanche photomultiplication triggers the OFF-to-ON transition

**Check.** The claim names a mechanism. Fig. 4 gives V_BO and ON-state voltage against power, which shows that light lowers V_BO; it gives no photocurrent gain, no wavelength dependence, no power law, no reference spot size and no control for heating. The paper itself shows that raising the temperature lowers V_BO at CG > 0 (Fig. 3e); laser power of 70 µW over a micrometre-scale spot, partly absorbed by a bilayer on SiO2, may heat the junction (not quantified here, an assumption). In a light-triggered thyristor the photocurrent usually acts as a gate current (Moll et al., C-006, not opened), which needs no avalanche. The conclusion's phrase "suppressing avalanche strength through photocarrier generation" and the text's "enabling impact ionization at a smaller bias" describe opposite effects on the avalanche. The paper's own n for light (F-05) is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p. 9, Fig. 4; Conclusion p. 11
- **Would settle it:** The power dependence of the photocurrent below V_BO, a wavelength below and above the gap, and pulsed illumination to separate heating from photocarriers.
- **Summary:** Light lowers V_BO, but avalanche photomultiplication is asserted without photocurrent gain, wavelength or heating controls.

### F-03: V_BO falls monotonically with optical power

**Check.** Fig. 4c: four powers, medians 70, 54, 32, 17 V, with box ranges that barely overlap. The trend is monotonic over the four points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Median V_BO falls at each of the four powers.

### F-04: ON-state voltage falls with optical power

**Check.** Fig. 4d: at a given anode current the ON-state voltage is about 30–37 V dark and about 5–10 V at 70 µW, falling at each power. The observation holds as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** ON-state voltage falls at each of the four powers.

### F-05: Threefold decrease in the impact-ionization coefficient at 0.74 µW

**Check.** No figure or table gives n or an ionization coefficient against optical power; the text mixes "impact ionization coefficient" and "impact ionization index", which are different quantities. The statement cannot be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; no data
- **Would settle it:** The Fig. 1f-type fit repeated under light, with the same definition of M.
- **Summary:** A threefold change is stated without data, and the quantity is named inconsistently.

### F-06: Laser spot size of 0.1 µm

**Check.** The Fig. 4a caption gives "spot size 0.1µm"; Methods give "spot size ~ 1µm and step size ~ 0.1µm" for the photocurrent mapping and a 100× objective for Raman. The two statements disagree by a factor of 10. A far-field 532 nm spot cannot be 0.1 µm: the diffraction limit is about 0.3 µm for numerical aperture 0.9 and about 0.2 µm for 1.4 (calculation, standard optics, assuming a 100× objective of that aperture). The Fig. 1e peak width (about 0.8 µm) fits the Methods value. With junctions about a micron apart the spot size sets whether J1 and J3 are also illuminated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a caption p. 10 vs Methods p. 12
- **Summary:** The caption's 0.1 µm spot disagrees with the Methods' ~1 µm and the diffraction limit.

## Group F summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 (G-04), F-03
- Registry changes made in this phase: none
