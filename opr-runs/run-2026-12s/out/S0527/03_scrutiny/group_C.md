# Scrutiny, group C: Valence-band offsets

### C-01: offset values and uncertainty

**Claim (verbatim).** "The extracted VBO values increase from ~0.29 ± 0.02 eV for Si/l-GeSn to ~0.39 ± 0.02 eV for Si/m-GeSn, and ~0.57 ± 0.02 eV for Si/h-GeSn" (Results, p. 15; Table 1; Fig. 7)

**Internal evidence.** Recomputed all nine Kraut combinations from Table 1: 0.29, 0.30, 0.27; 0.39, 0.41, 0.37; 0.59, 0.57, 0.54 eV, as tabulated (means 0.29, 0.39, 0.57). For h-GeSn, Fig. 6 and the text give interface Ge 3d5/2 = 29.77 and Sn 4d5/2 = 24.73 eV but Table 1 gives 29.73 and 24.77; with the figure values the three results become 0.55, 0.57, 0.58 (same mean). No origin is given for ± 0.02 eV; the three core levels are not independent (same VBM) and their half-spread is already 0.015 to 0.025 eV.

**Literature.** Kraut et al. report ± 0.02 eV for the core-to-VBM energy using a 'highly precise method' of locating the edge [C-001] (abstract; that it is a fitted valence-band model is recall); this paper uses a straight-line edge extrapolation with no stated fit window. The same group's Si reference differs by 0.09 eV (B-01). Their earlier result at 11 % Sn is 0.43 ± 0.031 eV [C-002].

**Alternatives.** Edge-fit window, Fermi-level and surface differences between cleaned pieces, and charging each shift the values by amounts not assessed.

**Standard practice.** P-2, P-10: uncertainty budget including VBM fits, repeats on more than one piece or spot.

**Strongest reading.** The Kraut arithmetic applied to one set of spectra per sample gives 0.29, 0.39 and 0.57 eV; the uncertainty is probably 0.1 eV or more, not 0.02 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 6; C-001; C-003
- **Would settle it:** VBM fit windows, a full uncertainty budget and repeat measurements.
- **Summary:** Arithmetic reproduces; quoted ±0.02 eV is not supported.

### C-02: systematic increase with Sn

**Claim (verbatim).** "The valence-band offset increases systematically from ~0.29 to ~0.57 eV with increasing Sn composition" (Abstract, p. 1; Conclusion, p. 18)

**Internal evidence.** Splitting Table 1 into parts (Ge 3d): bare-surface (core - VBM) is 29.06, 29.19, 29.43 eV, a change of 0.37 eV; the interface Si 2p - Ge 3d separation is 70.11, 70.08, 70.04 eV, a change of -0.07 eV (-0.11 eV with the Fig. 6 value). The whole trend therefore comes from the bare-surface reference measurements, not from the junction. Sn levels behave the same way.

**Literature.** Ge 3d to valence edge is 29.55 ± 0.02 eV for Ge [C-001] (taken here, from recall, to be the 3d centroid, about 29.32 eV for 3d5/2). A change of 0.37 eV over 3.6 at.% Sn is large for a core-to-edge separation. Estimate (calculation): with a Ge to Sn valence offset of 0.55 eV [C-004] linear in x, 0.036 x 0.55 = 0.02 eV; strain adds of order 0.02 to 0.03 eV (deformation potential b about -2 eV, recalled). Expected change about 0.04 eV (0.02 to 0.08), against 0.28 eV. The same group's grafted Si/Ge gives 0.21 eV [C-003], so 8.8 % Sn adds 0.08 eV and the next 3.6 % adds 0.28 eV.

**Alternatives.** Errors in the VBM extrapolation, different Fermi-level or surface states after CMP and cluster cleaning, different strain and layer structure (h-GeSn is a graded stack with 1.56 nm roughness), and different interface oxide (B-04). None is tested.

**Standard practice.** P-4: a Ge (x = 0) reference in the same series and repeats. P-11: core-to-VBM constancy.

**Strongest reading.** All three samples give a type-I offset with the GeSn edge above that of Si, and the computed value is larger for more Sn. The size of the increase is not established as an effect of composition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-001; C-004; C-003
- **Would settle it:** Core-to-VBM energies on several pieces per composition plus a Ge control, with VBM fits shown; hard X-ray or synchrotron valence spectra.
- **Summary:** Trend rests wholly on bare-surface references and is unexpectedly large.

### C-03: range stated in introduction

**Check.** Abstract, Table 1, p. 15, Fig. 7 and the conclusion all give 0.29 eV for l-GeSn; no value of 0.23 eV appears in the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 1, Table 1
- **Would settle it:** Correct the number.
- **Summary:** 0.23 eV conflicts with 0.29 eV everywhere else.

### C-04: effective offsets

**Check.** This follows from the stated 5-cycle Al2O3 interlayer and is a limitation the paper states itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct framing of an interlayer junction.

### C-05: role of interlayer

**Check.** No transport, interface-state or control-without-Al2O3 data are shown here. The same group's Si/Ge comparison reports 0.08 eV for a directly bonded junction and 0.21 eV for an Al2O3-grafted one [C-003], which suggests the interlayer route is not electrostatically neutral.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 17; C-003
- **Would settle it:** Junction transport or a directly bonded control at one composition.
- **Summary:** No evidence here; interlayer can shift offsets.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
