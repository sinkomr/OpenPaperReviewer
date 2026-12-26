# Phase 3: Group B, Dielectric trimming

### B-01: Aluminium etch removes some silicon

**Check.** Fig. 5(a) shows the step and Fig. 7 gives 0.27 µm etch depth for the unetched chip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in SEM and profilometry

### B-02: Anisotropic etch is smooth and vertical

**Check.** Fig. 5(b) shows a near-vertical wall with fine vertical striations and a featureless bottom at the image resolution. No roughness value is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Qualitative SEM agrees

### B-03: CHF3 step smooths the trench floor

**Claim (verbatim).** "the subsequent CHF3 step substantially reduces the bottom-surface roughness, confirming that the hybrid process recovers a smooth bottom surface while retaining the isotropic profile." (§2.2, Fig. 6)

**Internal evidence.** The two insets of Fig. 6 are taken from different angles and fields and carry no scale bar, so the roughness reduction cannot be quantified. Fig. 5(c,d) do show a floor smoother than the granular surface in Fig. 6(a).

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Differences in magnification, tilt or charging can change apparent roughness.

**Standard practice.** Quantitative roughness (P-3).

**Strongest reading.** The floor looks smoother in SEM after the CHF3 step and the undercut remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** AFM roughness of the trench floor before and after the CHF3 step on matched chips.
- **Summary:** Qualitative SEMs with different views and no scale bars

### B-04: Ultra-smooth, low-defect surface

**Claim (verbatim).** "producing an ultra-smooth silicon surface with minimal defects and redeposition." (Abstract)

**Internal evidence.** No roughness number, defect measurement or surface chemistry of etched silicon appears. 'Minimal defects and redeposition' rests on SEM appearance alone.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** A surface can look smooth in SEM and carry a damaged or polymer-containing layer; CHF3 plasmas are known to leave fluorocarbon films (field knowledge, not checked against a source in this review).

**Standard practice.** Metrology and chemistry of the treated surface (P-9).

**Strongest reading.** The treated floor is visibly smoother in SEM.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; no roughness, defect or chemical measurement of silicon
- **Would settle it:** AFM roughness of the etched silicon, and XPS or STEM-EELS for redeposited and oxidized material.
- **Summary:** Only SEM appearance is shown; defects and redeposition were not measured

### B-05: Rtropic and Stropic differ only in sidewall roughness

**Claim (verbatim).** "share the same profile and differ only in sidewall roughness, set by the RIE chamber pressure (60 mTorr versus 5 mTorr; see Supplementary Note S1)." (§2.2, Fig. 5(c,d))

**Internal evidence.** Fig. 7 gives 3.88 and 4.25 µm depth. No sidewall roughness value or cross-section dimension is given. Chamber pressure in SF6 RIE changes ion energy, radical flux, isotropy and etch rate as well as roughness.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Differences in undercut, depth, damage or passivation residue.

**Standard practice.** Show the one-variable change (P-7).

**Strongest reading.** Two recipes at different pressures give profiles that look similar in SEM.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 etch depths 3.88 and 4.25 µm; Fig. 5(c,d)
- **Would settle it:** Cross-sections of both profiles with dimensions, sidewall roughness values, and surface chemistry.
- **Summary:** Pressure changes more than roughness, depths differ, and no roughness measurement is reported

### B-06: Frequency rises with etch depth

**Check.** Median frequency rises from 6.47 GHz (0.27 µm) to 7.29 GHz (4.25 µm) while designed lengths are the same. Kinetic inductance of the same 300 °C film is presumably fixed across the chips.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic shift as expected

### B-07: Post-fabrication trimming

**Claim (verbatim).** "By masking the metal with a protective resist and locally deep-etching the exposed substrate, individual resonators can be trimmed toward their target frequencies after the base layer has been defined." (§2.2)

**Internal evidence.** No local, masked etch of a single resonator is reported.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-5.

**Strongest reading.** Etch depth shifts frequency at chip level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.2, Fig. 7
- **Would settle it:** Etch one masked resonator on a measured chip and remeasure it and its neighbours.
- **Summary:** Chip-level shift shown; local trimming not demonstrated

### B-08: SF6 roughness from redeposition

**Claim (verbatim).** "SF6 etching leaves sidewall and bottom roughness arising from silicon redeposition during the etch process [21, 48]." (§1)

**Internal evidence.** The claim is imported.

**Literature.** The review [21] mentions redeposition of silicon in argon-ion-milled structures, not SF6 etching [C-005]. The etch study [48] could not be opened [C-006].

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-9.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005; C-006
- **Would settle it:** A passage in an opened source that attributes SF6 etch roughness to silicon redeposition.
- **Summary:** One cited review does not say it; the other source could not be read

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see the Depends on lines of the registry
- Registry changes made in this phase: none
