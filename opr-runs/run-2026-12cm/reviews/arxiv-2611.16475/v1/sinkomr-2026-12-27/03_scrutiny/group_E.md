# Phase 3: Group E, Resonant Raman

### E-01: Raman jumps match PL

**Check.** Raman jumps coincide with E_c^f and E_c1^b. The second backward step at -0.033 V/nm seen in PL is not evident in Fig. 5e.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Jumps at +0.033 and -0.019 V/nm.

### E-02: All modes hysteretic

**Claim (verbatim).** "All modes show hysteretic intensity changes, most pronounced in the XX channel" (p. 9)

**Internal evidence.** BM, A1g, B2g and E2g are shown; the shear mode (SM) is in Fig. 5a only.

**Literature.** None.

**Alternatives.** Not assessable for SM.

**Standard practice.** Show SM versus field. (P-12)

**Strongest reading.** Four of the five listed modes show hysteresis.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** SM amplitude versus field.
- **Summary:** The shear mode's field dependence is not shown.

### E-03: Frequencies and widths unchanged

**Claim (verbatim).** "while the mode frequencies and linewidths remain essentially unchanged (Section S5)." (p. 9)

**Internal evidence.** Maps in Fig. 5b-d show no obvious shift, but fitted values are not in the main text.

**Literature.** None.

**Alternatives.** Sub-pixel shifts cannot be judged from the maps.

**Standard practice.** Plot positions and widths. (P-2)

**Strongest reading.** No shift is visible at map resolution.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Section S5.
- **Summary:** Fit results are in Section S5.

### E-04: Collapse on effective field

**Check.** Fig. 5f shows the overlap. With Eeff = Ein + sEex, a BA point at E and an AB point at -E coincide for any value of Ein, so the collapse shows that the two states are mirror images; it does not test Ein = 0.091 V/nm, which only shifts the axis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds approximately; follows from mirror symmetry for any Ein.

### E-05: Raman readout correlated with polarization

**Claim (verbatim).** "Ferroelectric modulation of resonant Raman scattering provides a complementary readout, with hysteretic intensities correlated with the polarization-dependent interlayer field." (Abstract; Fig. 5)

**Internal evidence.** BM, A1g and B2g amplitudes are hysteretic (Fig. 5e), jump at the PL switching fields, and forward and backward loops mirror each other, so that they fall on one curve against the polarization-signed field (Fig. 5f). The frequencies show no visible change.

**Literature.** Resonant enhancement of bilayer WSe2 Raman modes near 532 nm is reported [C-011].

**Alternatives.** Changes in stack interference or absorption with gate voltage would not switch abruptly with the stacking; doping is held near neutrality.

**Standard practice.** Excitation-energy dependence is not needed for the correlation, only for its mechanism (E-06). (P-10, P-19)

**Strongest reading.** Established as a readout on this device. The collapse itself does not determine the field scale (E-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Hysteresis follows the polarization state.

### E-06: Resonance shift causes modulation

**Claim (verbatim).** "Ferroelectric switching shifts the relevant excitonic resonance through band-alignment changes, producing the observed hysteretic Raman intensity." (p. 9)

**Internal evidence.** Only one excitation wavelength (532 nm) is used and no reflectance or excitation profile of the C exciton is shown against field. Unchanged phonon frequencies (S5) argue against phonon renormalization, not for a shifted resonance.

**Literature.** Ref. 52 shows resonance of 3R WSe2 Raman intensity with the C exciton, with no field dependence [C-011].

**Alternatives.** A field-induced change in the resonance's oscillator strength, linewidth or layer character, or in electron-phonon matrix elements, would give the same single-wavelength amplitudes. Interlayer absorption at 2.33 eV need not track the K-valley band offsets.

**Standard practice.** Excitation-energy or reflectance measurement in both states (P-19). (P-7, P-19)

**Strongest reading.** Raman amplitude depends on the signed interlayer field; a resonance shift is a reasonable hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 5 (single excitation energy)
- **Would settle it:** Reflectance of the C exciton, or a Raman excitation profile, at several fields in both states.
- **Summary:** No shift of the C resonance is measured.

### E-07: 532 nm resonant with C exciton

**Check.** Ref. 52 reports enhancement with the C exciton, 532 nm lying near it in 3R WSe2 at 4 K, with its strongest discrete wavelength at 520 nm [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. 52 says so.

### E-08: Strongest modulation in out-of-plane modes

**Claim (verbatim).** "The strongest modulation occurs for XX-channel modes dominated by out-of-plane vibrations" (p. 9, Fig. 5e)

**Internal evidence.** Read from Fig. 5e, BM spans about 0.3-1.0 and B2g 0.36-1.0, but A1g only 0.72-1.0. E2g and SM amplitudes are not extracted.

**Literature.** None.

**Alternatives.** Different background treatment could change relative depths.

**Standard practice.** Quantify all modes (P-12). (P-12)

**Strongest reading.** BM and B2g are strongly modulated; the A1g mode, also out-of-plane, much less.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Would settle it:** Fitted E2g and SM amplitudes.
- **Summary:** A1g modulates weakly; XY modes are not quantified.

### E-09: Weaker at higher temperature

**Claim (verbatim).** "The resonant enhancement weakens at higher temperature due to thermal broadening (Section S5)." (p. 9)

**Internal evidence.** Not in the main text.

**Literature.** Ref. 52 finds temperature-dependent resonance shifts in this material [C-011].

**Alternatives.** A thermal redshift of the C exciton, not only broadening.

**Standard practice.** Show the data. (P-2)

**Strongest reading.** None from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Section S5.
- **Summary:** Temperature data are in Section S5.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
