# Phase 3: Group C — Magnetization and torque

Passages re-read: p. 6, Fig. 3 (viewed at 220 dpi; Fig. 3d 25 K panel at 400 dpi), Methods p. 16–17.

### C-01: Diamagnetic onset at ~18 K

**Check.** Fig. 3a: the ZFC curve turns down at ~18 K and the FC curve drops slightly at the same temperature, matching the resistive onset (B-05). Seven crystals, 100 Oe.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Shielding fraction ~26%

**Claim (verbatim).** "The superconducting shielding fraction is estimated to approach 26%" (p. 6)

**Internal evidence.** Fig. 3a: ZFC 4πχ falls from ≈ +0.02 at 18 K to ≈ −0.275 at 2 K and is still falling at 2 K (no saturation). The density, crystal orientation, demagnetization correction and holder background are not stated (P-34, P-37, P-38). Both ZFC and FC are positive above Tc (≈ +0.06 at 40 K) and differ from each other between 18 and 40 K. A dimensionless volume susceptibility of order +0.06 is far larger than ordinary Pauli or Curie paramagnetism and history-dependent, which is typical of a ferromagnetic component; reduced nickelates often contain Ni metal. This background is neither identified nor subtracted (P-35, P-36).

Demagnetization, recomputed: for a 0.2 × 0.2 × 0.06 mm prism (typical crystal size, Methods p. 14) the magnetometric factor from Aharoni's analytic expression [C-012] is N ≈ 0.61 with H along the thin axis and N ≈ 0.19 in-plane (check: 0.61 + 2 × 0.19 = 1.0; the same code gives 1/3 for a cube). If no correction was applied, the true fraction would be 0.275 × (1 − N) ≈ 11% (H ∥ c) to ≈ 22% (H in plane). If the 26% is already corrected, the paper does not say so.

**Literature.** A later study of reduced La5Ni4O10 crystals reports measuring with the field in the plane of the platelets to minimise demagnetization and subtracting "the ferromagnetic Ni and diamagnetic background contributions by separately measuring several over-reduced crystals" [C-010], which is the standard of practice this claim is measured against.

**Alternatives.** The positive background could shift the apparent baseline; the uncorrected value could overstate the fraction by up to ~2.4×.

**Standard practice.** CL-SUPERCONDUCTIVITY item 2 (P-24) requires a stated volume and demagnetizing correction; not met as reported.

**Strongest reading.** A sizeable ZFC shielding signal, of order 10–30% of full shielding depending on the unstated correction, develops below 18 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Methods p. 17; C-012; C-010
- **Would settle it:** the orientation, density and demagnetization factor used, with the background of over-reduced or non-superconducting crystals subtracted.

### C-03: Fraction limited by oxygen inhomogeneity

**Check.** Asserted without evidence; no measurement of oxygen distribution is made on the crystals (A-07). Cracking, a minority phase (A-04) or demagnetization (C-02) are equally possible limits.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** spatially resolved oxygen or superconducting-fraction mapping (e.g., local magnetic imaging) on the same crystals.

### C-04: M(H) hysteresis of a type-II superconductor

**Check.** Fig. 3b shows a large, roughly symmetric loop at 2 K (±1.3 emu/g near zero field) with a virgin curve going diamagnetic to a minimum at ~950 Oe, the shape expected for a pinned type-II superconductor. The ferromagnetic-like background seen in Fig. 3a would add a small loop of its own; the loop here is dominated by the diamagnetic, superconducting shape.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Hc1 ≈ 950 Oe

**Claim (verbatim).** "From the initial low-field response, we estimate a lower critical field of approximately 950 Oe." (p. 6)

**Internal evidence.** The arrow in Fig. 3b marks the minimum of the virgin curve, which is the field of full penetration rather than Hc1 (usually taken where M(H) first departs from linearity). No demagnetization correction is applied or mentioned; for platelets, Hc1 = H_applied/(1 − N) at first penetration, which would raise the value, while choosing the departure from linearity would lower it. No uncertainty.

**Strongest reading.** The virgin magnetization reaches its minimum near 950 Oe at 2 K; Hc1 itself is not determined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** M(H) virgin curves at several temperatures with the deviation-from-linearity criterion and a stated demagnetization correction.

### C-06: Jc ≈ 2000 A cm⁻²

**Claim (verbatim).** "Applying a spherical-sample approximation to the loop width yields a critical current density of about 2000 A cm-2 (see Methods for details)." (p. 6)

**Internal evidence.** Methods give Jc = 5ΔM/(2R), with R "determined based on the total mass" of the seven crystals. Recomputed: ΔM near H = 0 read from Fig. 3b ≈ 2.4 emu/g; with an assumed density of ≈ 7.0 g/cm³ (lattice parameters are in the missing ED Table 1; 7.0 is the reviewer's estimate), ΔM ≈ 17 emu/cm³. One sphere of mass 0.287 mg has R ≈ 0.021 cm. The paper's formula gives 2.5 × 17/0.021 ≈ 2,000 A cm⁻², reproducing its value. The fully penetrated Bean sphere, derived by the reviewer, has M = 3πJcR/32 (SI), i.e. Jc ≈ 17ΔM/R in practical units (ΔM in emu/cm³, R in cm), which gives ≈ 13,000 A cm⁻² from the same inputs. Treating seven separate crystals as one sphere of their combined mass overstates the current-loop size; using a single crystal's dimensions would raise Jc further. The paper's formula is not one of the standard Bean forms, and its units are not given.

**Alternatives.** Since only ~25% of the material superconducts and the crystals are cracked, the relevant loop size is the size of superconducting grains, which is unknown.

**Strongest reading.** Jc at 2 K is of order 10³–10⁴ A cm⁻²; the stated value follows from a non-standard coefficient and an ensemble radius.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 17; Fig. 3b
- **Would settle it:** the formula's derivation and units, and Jc computed for a single crystal of measured dimensions.

### C-07: Jc "comparable to La2PrNi2O7 films" and "supports a bulk superconductivity"

**Claim (verbatim).** "This value demonstrates appreciable current-carrying capability in the La6Ni5O12 crystals, which is comparable to that of La2PrNi2O7 films [36] and supports a bulk superconductivity." (p. 6)

**Internal evidence.** No Jc value for [36] is quoted. The value compared is itself uncertain by an order of magnitude (C-06).

**Literature.** The abstract of [36] reports that "the critical current density at 1.4 K is 100-fold larger than previous reports" without a number; the full text could not be opened [C-006].

**Alternatives.** Hysteresis and a finite magnetic Jc arise equally in granular, filamentary or minority-phase superconductors; Jc is not a measure of the superconducting volume and does not distinguish bulk from filamentary superconductivity.

**Strongest reading.** The crystals carry a magnetically measurable critical current.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: p. 6; C-006
- **Would settle it:** the comparison value from [36] at the same temperature and field, and a bulk argument that rests on a volume-sensitive probe instead.

### C-08: Torque τ(T) anomaly at ~18 K

**Check.** Fig. 3c (crystal S3, the zero-resistance crystal) shows τ on a log scale rising by three decades from ~0.1 at 19 K to ~100 at 2 K, with a clear break near 18.5–19 K. Consistent with B-05 and C-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-09: Torque hysteresis shows flux pinning

**Check.** Fig. 3c inset and 3d: M⊥(H) at 2, 5, 10, 15 K shows loops whose amplitude falls from ~200 to ~5 a.u. with warming, the behaviour of pinned vortices. A small residual loop remains at 25 K (see C-11), so a minor non-superconducting hysteretic contribution is present, but the large low-temperature loops are superconducting. Raw τ(H) curves are in ED Figs. 5, 6 (not supplied).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-10: Torque on an individual crystal "verifies" bulk superconductivity

**Claim (verbatim).** "Measurements of the magnetic torque τ(H, T) on an individual crystal further verify the occurrence of bulk superconductivity." (p. 6)

**Internal evidence.** Torque is reported in arbitrary units, with no calibration of the cantilever (P-22) and no crystal volume, so it gives no superconducting volume fraction. The paper introduces it to "circumvent the issue of large-scale oxygen inhomogeneity", but a torque signal from a single crystal is equally produced by superconducting regions that occupy a small part of it. M⊥ = τ/μ0H also diverges as H → 0, which amplifies small offsets near zero field.

**Literature.** Not needed.

**Alternatives.** Filamentary or minority-phase superconductivity within the crystal gives the same τ(T) break and hysteresis.

**Standard practice.** Bulk superconductivity is normally shown by a volume-sensitive probe: corrected shielding fraction or a thermodynamic anomaly (P-10, P-24, P-25).

**Strongest reading.** Torque shows superconductivity with flux pinning in the individual crystal S3; it does not show what fraction of that crystal superconducts.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, d; Methods p. 16
- **Would settle it:** a calibrated torque or magnetization measurement on S3 with its volume, giving a shielding fraction for that crystal.

### C-11: Fig. 3d caption: hysteresis "vanishes at 25 K"

**Claim (verbatim).** "The hysteresis width progressively narrows upon warming and vanishes at 25 K, well above the superconducting transition temperature." (Fig. 3d caption)

**Internal evidence.** The 25 K panel of Fig. 3d shows two distinct branches for |μ0H| below ~0.5 T on both field polarities (viewed at 400 dpi), i.e. a narrow but visible loop. The main text says instead that the loop "becomes significantly suppressed at 25 K" (p. 6), which matches the figure. A loop above Tc = 18 K cannot be superconducting; it fits the ferromagnetic-like background seen in Fig. 3a.

**Strongest reading.** The loop is much reduced at 25 K but has not vanished.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d (25 K panel); p. 6
- **Would settle it:** the 25 K and 40 K τ(H) data (ED Fig. 5, 6) plotted as τ, not τ/H, with the branch difference quantified.

### C-12: Conclusion of bulk superconductivity in single crystals

**Claim (verbatim).** "Since the diamagnetic shielding effect and the evolution of hysteretic M⊥(H) and M(H) consistently point towards the same transition temperature of Tc ≈ 18 K, we conclude that the bulk superconductivity developed below this temperature in La6Ni5O12 single crystals." (p. 6)

**Internal evidence.** The Tc agreement between probes is shown (C-01, C-08, B-05). Agreement of Tc between probes shows that one superconducting transition is seen by all of them; it does not show that the superconductivity is bulk. The only volume-sensitive quantity on crystals is the shielding fraction, which is uncorrected and of order 10–30% (C-02); hysteresis and Jc (C-04, C-06, C-09) are not volume measures. The thermodynamic evidence (D-01, D-04) comes from a pressed polycrystalline pellet, not from the single crystals.

**Literature.** For comparison, a prior preprint on bulk (La,Pr)4Ni3O8 crystals interprets a shielding fraction of a few percent as non-percolative, possibly filamentary superconductivity [C-009]; the present 10–30% is much larger.

**Alternatives.** Superconductivity confined to the less-reduced or more-reduced regions of each crystal (A-04, A-07) gives the same Tc agreement.

**Standard practice.** P-24 (shielding with demagnetization) and P-25 (Cp on the same material) are the items that would carry "bulk" for the crystals.

**Strongest reading.** The single crystals superconduct below ~18 K with a substantial shielding fraction (order 10–30%); bulk superconductivity of the crystals is not established by the magnetic data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–d; p. 6; C-009
- **Would settle it:** a demagnetization- and background-corrected shielding fraction for individual crystals, or Cp on an assembly of single crystals.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-12
- Registry changes made in this phase: none
