# Group B: Zero-field state and baseline

### B-01: Vortex ground state

**Claim (verbatim).** "Correlative magnetic force microscopy (MFM) and ODMR measurements reveal a flux-closure vortex state at zero applied magnetic field" (Introduction, p. 3; Fig. 3b,c)

**Internal evidence.** Fig. 3b shows no bipolar contrast inside the disk. The strong bright crescent follows the topographic rim of Fig. 3a. No vortex core is identified, which the paper says openly (p. 8).

**Literature.** A vortex is the expected state of a soft disk of this size; MFM has imaged cores in 50 nm permalloy dots [C-007]. Refs. [25], [26] are not direct evidence for this disk.

**Alternatives.** A multidomain or saturated state would show strong interior contrast and is disfavoured.

**Strongest reading.** Zero-field state consistent with a vortex, as expected; chirality and core not observed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-007
- **Summary:** Expected state for this geometry and MFM shows no dipolar domain contrast; no core is resolved.

### B-02: Zero-field null

**Claim (verbatim).** "no spatially resolved Zeeman contribution from the Py stray field is detected under zero-field conditions." (Results, p. 9; Fig. 3c)

**Check.** Fig. 3c spans about 50-77 MHz with no ring at any disk position (colour reading ±8 MHz). This is a useful null for the edge signal of Fig. 3d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The zero-field map is flat to within tens of MHz.

### B-03: Upper bound at zero field

**Claim (verbatim).** "confirms that the out of plane stray-field contribution from the Py disk is negligible under zero-field conditions." (Results, p. 9)

**Internal evidence.** With E0 ≈ 61 MHz, a pixel reading 77 MHz allows |Bz| up to √(77² − 61²) MHz / 28 MHz/mT = 1.7 mT.

**Alternatives.** Strain or charge variation and a small field cannot be separated in E.

**Strongest reading.** No edge field above about 1-2 mT at zero applied field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** An explicit upper bound from the zero-field map.
- **Summary:** The map bounds the field at about 1.7 mT, it does not show it to vanish.

### B-04: Pixel-wise zero-field referencing

**Claim (verbatim).** "By referencing each pixel to its local zero-field splitting and correcting for a residual out-of-plane bias field, we quantitatively reconstruct the out-of-plane stray-field distribution" (Abstract)

**Internal evidence.** Eq. 7 needs E0 at the same physical position as each field-on pixel. The zero-field map (Fig. 3c) covers about 6.5 × 5.3 µm; the field-on map (Fig. 3d) covers 9.0 × 6.7 µm, with the disk reaching x ≈ 8 µm. In a common frame part of the disk has no baseline, so the frames must differ, and Fig. 3c contains no visible disk outline to align them by. No registration is described in the main text; S3, S4 or S10 might.

**Alternatives.** Subtracting a uniform E0 ≈ 61 MHz would give nearly the same edge values: at E_eff = 320 MHz a ±8 MHz error in E0 changes |Bz| by less than 0.1 mT. It matters in the low-field regions (several mT level and below).

**Defence.** Peak values and the two arcs survive any plausible registration error. The headline is about the method, though: its baseline registration is not shown, its bias value is not established (C-04) and the plotted maps and quoted extrema disagree on how it was applied (C-07).

**Standard practice.** Co-registered baseline maps (P-5).

**Strongest reading.** The splitting was converted to |Bz| with a zero-field baseline near 60 MHz; that per-pixel referencing improves the result is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 3d, Eqs. 5-7
- **Would settle it:** The E0 map on the same coordinates as Fig. 3d, with the registration procedure and a comparison against a uniform E0.
- **Summary:** A zero-field baseline is used, but pixel-to-pixel registration of the two maps is neither shown nor described.

### B-05: Core not resolved

**Claim (verbatim).** "the associated magnetic signal is spatially averaged and cannot be resolved in the present ODMR measurements." (Results, p. 9)

**Check.** The stated pitch agrees with the 0.20 µm cells measured in Fig. 4a. A core of order 10-20 nm is far below this; the 16 nm estimate itself is in missing S6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9
- **Summary:** A core of order 10 nm cannot be resolved with a 200 nm pixel and spot.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
