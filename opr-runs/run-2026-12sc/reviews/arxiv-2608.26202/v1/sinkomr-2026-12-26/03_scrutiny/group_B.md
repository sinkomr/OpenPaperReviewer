# Scrutiny, group B: Designs and design mechanisms

### B-01: Sixteen modified architectures

**Claim (verbatim).** "we fabricated and tested prototype Ti TES wafers containing 16 modified detector architectures designed to broaden the superconducting transition and reduce the transition steepness (α)." (Abstract)

**Internal evidence.** Table 1 gives data for all 16. Sec. 2.1 and the Table 1 caption say α1 is the unmodified control.

**Literature.** Not a literature question.

**Alternatives.** None.

**Standard practice.** P-9.

**Strongest reading.** 16 architectures were fabricated and measured: one control and 15 variants.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; Table 1 caption
- **Would settle it:** Write "15 modified architectures and a control".
- **Summary:** Sixteen architectures were tested, of which α1 is the unmodified control, so 15 are modified.

### B-02: Unreleased devices suffice to measure α

**Claim (verbatim).** "Because measuring α does not require released detectors, this approach shortens the fabrication process." (Sec. 1)

**Internal evidence.** No released-device α is shown. Sec. 5 says released α3 and α4 arrays are being fabricated.

**Literature.** Not addressed by a cited source. From recall (unverified): α at an operating point depends on current as well as temperature.

**Alternatives.** Release changes film stress and the thermal path, which matters for the strain-based flavors; operating current changes the transition shape (Sadleir et al. show current-dependent T_c in small Mo/Au devices [C-005]).

**Standard practice.** Normally one released and one unreleased device of the same design are compared (P-15).

**Strongest reading.** Unreleased devices give a relative screen of R(T) shape at the measurement current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Severity note (Phase 7):** Sec. 5 defers the architecture choice to the released α3 and α4 arrays, so a caveat suffices; the transfer risk for the recommendation is carried by E-02.
- **Basis:** paper: Sec. 1; Sec. 5
- **Would settle it:** α of released and unreleased α1 (and α3, α4) from the same process, at the operating bias.
- **Summary:** R(T) can be measured unreleased, but transfer to released, voltage-biased detectors is not shown.

### B-03: Size reduction shifts weight to the contacts

**Claim (verbatim).** "uniform Ti contribution lessens while the fixed contact contribution makes up an increasing share of the total change in resistance." (Sec. 2.1)

**Internal evidence.** Table 1 gives 541, 453, 193, 106 for area 1, 1/2, 1/4, 1/8. No R(T) curves, R_n values or contact model are shown.

**Literature.** Sadleir et al. [C-005] find, in Mo/Au TESs between higher-T_c leads, that transition temperature shift and width scale roughly as 1/L². Different materials.

**Alternatives.** Longitudinal proximity effect from the Al leads as L shrinks gives the same trend, as would a change of R_n at fixed series resistance.

**Standard practice.** R(T) for each size with R_n and T_c (P-12, P-13).

**Strongest reading.** Median α falls as the Ti area is reduced on this wafer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; C-005
- **Would settle it:** R(T) curves, R_n and T_c against TES length, compared with a proximity-effect model and a series-contact model.
- **Summary:** The size trend in α is measured, but no data separate contact share from length-dependent proximity effects.

### B-04: Narrow contact keeps Gint high

**Claim (verbatim).** "In α5 and α6, the Ti geometry is preserved, keeping Gint high, whilst reducing the contact gap by a factor of around two." (Sec. 2.1)

**Internal evidence.** No thermal measurement; the devices are unreleased.

**Literature.** None cited for this geometry.

**Alternatives.** G_int could change with the contact path.

**Standard practice.** Measured with a two-body response fit, as in [12].

**Strongest reading.** The Ti geometry is unchanged and the contact path is narrowed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Would settle it:** Complex-impedance or two-body response fit on released α5 and α6.
- **Summary:** No G_int is measured; the geometry change is described but its thermal effect is not tested.

### B-05: Au on top softens α

**Claim (verbatim).** "This directly broadens the resistance-temperature R(T ) transition, and softens α." (Sec. 2.1 (α7-α9))

**Internal evidence.** Table 1: α7 670, α8 651, α9 591; control α1 541, same wafer. A rank test on the binned Fig. 10 counts (this review) gives two-sided p ≈ 0.05, 0.09 and 0.44: no softening, and if anything a rise. The paper does not remark on this.

**Literature.** George et al. [C-002] report that bars or dots on Al-Mn TESs lowered α by factors of 2-8 at 0.6 R_n. Different film, metal geometry and method, so the expectation is reasonable but it is not borne out here.

**Alternatives.** Au may not make metallic contact; Au patterns may be too fine or thin to make separate T_c regions; a sigmoid fit may follow only the steepest of two steps.

**Standard practice.** R(T) curves for α1 and α7-α9 (P-12).

**Strongest reading.** Au patterns on top, as made here, did not lower median α.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 10; C-002
- **Would settle it:** R(T) curves of α1 and α7-α9, and a check of the Au-Ti interface.
- **Summary:** All three Au-on-top flavors have median α above the control: 670, 651, 591 against 541.

### B-06: Steps strain the Ti and lower α

**Claim (verbatim).** "This mechanical modification introduces an inhomogeneity in Tc , broadening R(T ), and lowering α." (Sec. 2.2 (α10, α11))

**Internal evidence.** α10 502, α11 658. α1 (541) is Ti-first on another wafer, so it is not a control for them. Within wafer 2, adding steps raised the median (rank test on binned counts, p ≈ 0.04). Likewise α12 (bars plus two extra steps, 57) is higher than α13 (bars only, 26).

**Literature.** No source cited for strain-induced T_c changes in this stack.

**Alternatives.** Step coverage, film thinning at edges or grain structure could act either way.

**Standard practice.** A flat Al-first Ti TES on the same wafer (P-4), and T_c or stress data.

**Strongest reading.** Devices with two and six Al steps have median α of 502 and 658.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; Sec. 2.2
- **Would settle it:** A step-free Al-first control on the same wafer, with R(T) curves.
- **Summary:** There is no step-free Al-first control, and six steps gave higher α (658) than two (502).

### B-07: α14-α16 isolate stack order

**Claim (verbatim).** "These TES flavors isolate whether the stack order itself affects the strength of the proximity-driven α reduction." (Sec. 2.2)

**Internal evidence.** Sec. 2.2 itself says bars below the Ti introduce a physical step that strains it, and wafer 2 uses the Al-first order. So α14-α16 differ from α7-α9 in Au position, topography, fabrication order and wafer. The observed difference is large (239, 303, 145 against 670, 651, 591; binned rank test p < 0.001 for each pair), but its cause is not isolated.

**Literature.** Not a literature question.

**Alternatives.** Wafer-to-wafer Ti properties; Al-first growth; step strain; a better Au-Ti interface when Au is deposited first.

**Standard practice.** Change one factor at a time (P-4).

**Strongest reading.** The under-Ti, Al-first versions have median α about 2-4 times lower than the on-top, Ti-first versions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.2; Fig. 9
- **Would settle it:** Au under Ti (planarised) and Au on top, on one wafer, plus an Al-first control without Au.
- **Summary:** Moving Au under the Ti also adds a step, changes the deposition order and changes wafer.

### B-08: Loop gain and time-constant separation

**Check.** The stability condition in [12] (effective thermal time above 5.8 electrical) tightens with loop gain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The stability condition in [12] (effective thermal time above 5.8 electrical) tightens with loop gain.

### B-09: Scale bar of Fig. 1

**Claim (verbatim).** "~310 mm" (Fig. 1)

**Internal evidence.** The label spans one detector in an optical-microscope image.

**Literature.** Ref. [11] preprint describes 18x18-pixel tiles with 648 detectors [C-001].

**Alternatives.** A typographical unit error.

**Standard practice.** P-9.

**Strongest reading.** The bar is presumably about 310 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-001
- **Would settle it:** Correct the unit.
- **Summary:** A single TES cannot be 310 mm long on a tile with 324 pixels; µm is evidently meant.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07
- Registry changes made in this phase: none
