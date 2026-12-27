# Phase 3: Group B

### B-01: β quasi-2D

**Check.** The β feature in Fig. 2a is a nearly straight line over kz = 4–7 Å⁻¹. Ref. [16] reports negligible β kz dispersion in a superconducting film [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001
- **Summary:** β is visibly straight in kz, in agreement with independent work.

### B-02: Modulation period

**Check.** 2π/1.645 Å⁻¹ = 3.82 Å, as stated. The period is set by eye from two maxima with no uncertainty (P-2); it is about the intra-bilayer spacing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** The conversion is right and the length is of the bilayer scale.

### B-03: Bilayer interference

**Claim (verbatim).** "This modulation is a matrix-element effect associated with the bilayer bonding state, arising from interference between photoemission amplitudes from the two NiO2 layers"

**Internal evidence.** Intensity modulation with period 2π/d for d ≈ intra-bilayer spacing is what two-layer interference gives, I ∝ |1 ± exp(i kz d)|². Shown in Fig. 2a.

**Literature.** Cited [30], [34], [35]; ref. [16] attributes γ disappearance at some photon energies to matrix elements [C-001].

**Alternatives.** Photon-energy-dependent cross-section (ref. [29] notes this for intensity [C-003]) also varies the intensity but would not by itself give a periodic kz pattern.

**Standard practice.** No calculation of the matrix element is given; optional.

**Strongest reading.** Consistent with bilayer interference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001
- **Summary:** Period and mechanism match the standard bilayer interference picture.

### B-04: γ kF differs between 75 and 153 eV

**Claim (verbatim).** "The pronounced difference in the γ-band Fermi-crossing momenta at these two photon energies demonstrates the intrinsic kz dependence of the γ band"

**Internal evidence.** Fig. 2g and 2h, cropped from the embedded images: the γ MDC arrows are at k∥ ≈ 0.31 Å⁻¹ (75 eV) and 0.33 Å⁻¹ (153 eV), reading ±0.02 Å⁻¹; the red guide lines also end near the same momentum. The MDC peaks are about 0.2 Å⁻¹ wide. No difference is resolved. The α/β/γ peak assignments at 75 eV are two overlapping components (0.18 and 0.31). Independently, with V0 = 10 eV, the free-electron final state, kz = sqrt(0.2625·(Ek + V0) − k∥²) (Å⁻¹, eV; Ek = hν − 4.4 eV, work function assumed, binding energy zero) gives 4.59 Å⁻¹ (75 eV) and 6.44 Å⁻¹ (153 eV) at k∥ = 0.33 Å⁻¹, a difference of 1.85 Å⁻¹. The crystal kz period at fixed k∥ for a bilayer body-centred cell is 4π/c = 0.624 Å⁻¹ (c = 20.15 Å), so 1.85/0.624 = 2.97 periods: the two cuts are at nearly the same reduced kz. Over V0 = 5–20 eV the value stays between 2.85 and 3.04.

**Literature.** Ref. [16] states the γ kz period follows the bilayer spatial periodicity, half the unit cell [C-001], which is 4π/c.

**Alternatives.** A real dispersion would need inequivalent reduced kz. Even using the 1.645 Å⁻¹ matrix-element period drawn in Fig. 2a, the two cuts differ by only 1.13 periods.

**Standard practice.** P-8: the paper gives no kz period or reduced kz for the two cuts.

**Strongest reading.** Both photon energies show a γ crossing at about the same k∥.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g,h; paper: Fig. 2a; C-001
- **Would settle it:** γ kF at several hν spanning one 4π/c period (for example 65–90 eV), with fit uncertainties.
- **Summary:** The paper's own MDCs show the same γ momentum at 75 and 153 eV, which also sit at equivalent kz.

### B-05: STO γ surface spans measured kz

**Claim (verbatim).** "the γ band crosses EF at both kz sections, indicating that the γ Fermi surface extends across the measured kz range in the tensile-strained STO-grown film"

**Internal evidence.** γ crossings are visible at 75 and 153 eV (Fig. 2g,h). Those are nearly equivalent reduced kz (B-04), so they are one section of the zone sampled twice, not two.

**Literature.** Ref. [16] reports γ crossing at all kz in superconducting films [C-001], so an all-kz crossing in STO is plausible but not shown here.

**Alternatives.** The full 49–180 eV scan of Fig. 2a could show this, but γ is visible only in two windows and no γ kF(kz) is extracted.

**Standard practice.** P-8.

**Strongest reading.** γ crosses EF at the reduced kz probed by 75/153 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g,h; C-001
- **Would settle it:** γ crossing tracked through a full 4π/c period in one visibility window.
- **Summary:** Two equivalent kz points cannot show a crossing over the whole kz range.

### B-06: α pocket

**Check.** Fig. 2c carries a dashed α guide on broad intensity and Fig. 2e an α shoulder in the MDC; the square shape rests largely on the guide line (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,e
- **Would settle it:** Fitted α kF points on the map.
- **Summary:** An α feature is present; its square shape is not clearly shown.

### B-07: γ has pronounced 3D dispersion

**Claim (verbatim).** "With its pronounced three-dimensional dispersion, the γ band crosses the Fermi energy"

**Internal evidence.** Offered evidence: the dashed γ contour in Fig. 2a (a guide over broad intensity, bulging with the 1.645 Å⁻¹ intensity period rather than 4π/c) and the 75/153 eV comparison, which fails (B-04). No γ kF or band-top versus kz is extracted from the data.

**Literature.** Ref. [16] finds a distinct γ kz dispersion in superconducting SLAO films [C-001].

**Alternatives.** Matrix-element modulation of a broad feature can move apparent peak positions; nothing shown separates this.

**Standard practice.** P-8, P-2.

**Strongest reading.** γ probably disperses with kz, as independent work finds [C-001]; its size and period are not established by these data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001
- **Would settle it:** Fitted γ kF(kz) with errors, compared with a 4π/c-periodic model.
- **Summary:** Some γ kz dispersion is known from ref. 16, but this paper does not measure it.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
