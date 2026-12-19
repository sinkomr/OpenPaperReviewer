# Group D: Magnetic and torque evidence

### D-01: diamagnetic response at about 18 K

**Check.** Fig. 3a: ZFC 4πχ is ≈ +0.015 at 18 K, falls to ≈ −0.277 at 2 K; FC shows a kink at 18 K. Onset 18 ± 0.5 K from the plot. Consistent with the resistivity onset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows the diamagnetic onset at 18 K.

### D-02: shielding fraction about 26%

**Claim (verbatim).** "The superconducting shielding fraction is estimated to approach 26%" (p. 6)

**Internal evidence.** ZFC 4πχ(2 K) ≈ −0.277 ± 0.005, still falling at 2 K (not saturated). The normal-state background is positive (+0.02 at 18 K, +0.06 at 40 K), so the change from the extrapolated normal state is ≈ 0.30, which would give ≈ 30% if the same convention is followed. The volume used for normalization, the field orientation and the demagnetization factor are not stated (P-24). The crystals are platelets (0.2 × 0.2 × 0.06 mm, p. 14); in a perpendicular field the demagnetization factor N is near 1 for a thin plate [C-006]. For a measured value of −0.277, the intrinsic fraction f obeys measured = f/(1−N f), which gives f ≈ 0.24 for N = 0.5 and ≈ 0.22 for N = 0.9 (calculation). So the fraction lies between ≈ 22% and ≈ 30% depending on conventions the paper does not give. The values are also from "seven single crystal pieces" of unstated identity.

**Literature.** C-006: demagnetization correction is "necessary" for finite samples and N → 1 for an infinite plate in perpendicular field.

**Alternatives.** None for the sign of the shielding; shielding in a cracked crystal also measures how much current can circulate, which exceeds the superconducting volume if cracks allow it.

**Standard practice.** Quote shielding with the field orientation, demagnetization and volume basis (P-3, P-24).

**Strongest reading.** About a quarter (22–30%) of the sample volume shields at 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-006
- **Would settle it:** the field orientation, sample volume and demagnetization factor used.
- **Summary:** About 25% shields, but the convention is not stated and the range is 22–30%.

### D-03: fraction "limited by the inhomogeneity of oxygen content"

**Check.** No measurement of local oxygen content is offered; the paper says in the next section that it "will require future microscale characterization" (p. 5). The same fraction could be set by a minority phase, by cracks or by a surface layer; a closely related study in a trilayer nickelate leaves open that superconductivity sits in intergrowth defects and not in the matrix [C-008]. Stated as "likely", with no test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a spatially resolved oxygen or structure map of a crystal that shows the 26% shielding.
- **Summary:** An explanation of the fraction is offered without a measurement.

### D-04: M(H) hysteresis characteristic of a type-II superconductor

**Check.** Fig. 3b: at 2 K, ΔM near zero field ≈ 2.7 emu/g (upper branch +1.35, lower −1.35, ± 0.05); the virgin curve is negative and the loop has the sign and the zero-field peaks of a pinned type-II superconductor; it is still open at ±0.4 T (ΔM ≈ 1.4 emu/g). A ferromagnetic impurity would show same-sign saturation at high field instead. The virgin curve starts at −0.1 emu/g, not 0 (trapped flux). The loop is not corrected for a normal-state background. The signal is consistent with 100 Oe shielding: −0.277/(4π) × 100 Oe ≈ −2.2 emu/cm³ ≈ −0.3 emu/g for ρ ≈ 7 g/cm³ (calculation with an assumed density), as seen at the foot of the virgin curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** The loop has the sign, shape and size expected of pinned vortices.

### D-05: Hc1 ≈ 950 Oe

**Claim (verbatim).** "From the initial low-field response, we estimate a lower critical field of approximately 950 Oe." (p. 6)

**Internal evidence.** The arrow in Fig. 3b sits at the minimum of the virgin M(H) curve (M ≈ −1.05 emu/g at ≈ 0.10 T). Hc1 is the field at which the virgin curve departs from the linear Meissner line; the minimum is where flux has entered the whole sample, a larger field. For a platelet in a perpendicular field, the measured penetration field is also Hc1 times a factor of order 1/(1−N), so the effective value can be several times lower or higher than the intrinsic one depending on geometry (P-27, [C-006]). The method says Hc1 is "determined" from the loop (p. 17) without a stated criterion.

**Literature.** C-006 on demagnetization.

**Alternatives.** The number is a geometry-dependent penetration field.

**Standard practice.** Hc1 from the deviation from linearity, corrected for N (P-27).

**Strongest reading.** The virgin curve has a minimum near 0.1 T; this is an upper bound on the field at which flux begins to enter, and not an intrinsic Hc1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3b, p. 17; C-006
- **Would settle it:** the low-field virgin M(H) of a crystal with the field in the plate plane, fitted for the deviation from linearity.
- **Summary:** The marked field is the minimum of the virgin curve, not a demonstrated Hc1.

### D-06: Jc ≈ 2000 A cm⁻²

**Claim (verbatim).** "Applying a spherical-sample approximation to the loop width yields a critical current density of about 2000 A cm-2" (p. 6)

**Internal evidence.** The formula printed is Jc = 5ΔM(H)/(2R) with R from "the total mass" (p. 17); units of ΔM and R, the density and the field at which ΔM is read are not given. I could reproduce the value with ΔM ≈ 2.7 emu/g × an assumed density of 7 g/cm³ (a density I estimated from the formula unit and a guessed cell; assumption) ≈ 19 emu/cm³, and R = 0.021 cm for one sphere of the total mass 0.287 mg: Jc ≈ 2.2×10³ A/cm² (calculation). Seven separate crystals would give R ≈ 0.011 cm and ≈ 4×10³. My own derivation of the fully penetrated Bean state of a sphere gives M = (3π/32) Jc R, which in practical units is Jc ≈ 17 ΔM/R, about 7 times the printed coefficient of 2.5 (calculation; the Bean source [C-019] could not be opened, so this check is unverified and I do not rely on it for the verdict). If the printed formula has other units or an error, the quoted number is under- or over-estimated by a factor of that order. The number is a lower bound for local Jc in any case if only ≈ 25% of the volume superconducts.

**Literature.** C-019 metadata only.

**Alternatives.** Not applicable.

**Standard practice.** Give the formula with units, the dimensions, the field and the density used (P-2, P-26).

**Strongest reading.** A critical current density of the order of 10³ A cm⁻² in the loose sense of a self-field Bean estimate; the quoted figure depends on conventions the paper does not state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3b, p. 17
- **Would settle it:** the units, density, radius and field used, or the dimensions of the measured crystals.
- **Summary:** The number can be reproduced from the printed formula, but the formula's coefficient and units are not checked and may differ by a large factor.

### D-07: Jc "comparable" to La2PrNi2O7 films [36] and "supports a bulk superconductivity"

**Claim (verbatim).** "This value demonstrates appreciable current-carrying capability in the La6Ni5O12 crystals, which is comparable to that of La2PrNi2O7 films [36] and supports a bulk superconductivity." (p. 6)

**Internal evidence.** The comparison is between a self-field magnetic Bean estimate of a sample with ≈ 25% shielding at 2 K and a transport Jc of a film at a different temperature. A magnetic hysteresis in a cracked, partly superconducting crystal shows the presence of pinning, not that the superconductivity is bulk: a granular network of cracked pieces gives hysteresis too.

**Literature.** The abstract of [36] says "the critical current density at 1.4 K is 100-fold larger than previous reports" and does not give the value; the full text is not open access [C-013]. I could not compare with 2000 A/cm². Citation verdict: Could not access.

**Alternatives.** Intergranular currents in a connected network.

**Standard practice.** A comparison states both values, the temperature and the method (P-26).

**Strongest reading.** Cannot be stated: the cited value was not accessible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-013 (abstract only)
- **Would settle it:** the Jc value and temperature from [36], and the film's Jc measured by the same magnetic method.
- **Summary:** The comparison value in [36] could not be read, and Jc by itself does not separate bulk from granular superconductivity.

### D-08: torque on an individual crystal "verifies" bulk superconductivity

**Claim (verbatim).** "To circumvent the issue of large-scale oxygen inhomogeneity, we utilized magnetic torque … on an individual crystal further verify the occurrence of bulk superconductivity." (p. 6)

**Internal evidence.** Fig. 3c shows τ(T) at 0.5 T and 45° tilt on crystal S3, in arbitrary units, rising by about three orders of magnitude from 18 K to 2 K (≈ 0.1 to ≈ 100 a.u.), with a kink at 18 K. Fig. 3d shows M⊥(H) loops at 5, 10, 15 and 25 K. S3 is the sample with zero resistance (Fig. 2e), so a superconducting response of this individual crystal is shown. Torque in a.u. carries no volume fraction, so it cannot show that a fraction of the crystal is "bulk"; the paper's own ≈ 25% fraction comes from other samples. The claim that torque circumvents oxygen inhomogeneity is not demonstrated: the torque is a sum over the whole crystal, including any inhomogeneity. The calibration of the cantilever and the conversion M⊥ = τ/μ0H (valid for M ≪ H) are described (p. 16–17); in the superconducting state M is not small against H at 2 K (ΔM ≈ 2.7 emu/g against the 0.5 T drive, calculation with assumed density), so the M⊥ values are only approximate there.

**Literature.** The only support for the method is the thesis [40], not accessible.

**Alternatives.** A superconducting minority in the crystal would give the same signal at a lower amplitude.

**Standard practice.** Torque shows anisotropic magnetization; calibrated, it gives a volume fraction (P-9, P-10, P-13).

**Strongest reading.** The individual crystal S3 shows a superconducting torque response with a transition near 18 K and pinning hysteresis below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d, 2e
- **Would settle it:** torque calibrated to a magnetic moment (volume fraction) on the same crystal.
- **Summary:** Torque shows superconductivity in crystal S3, but in arbitrary units it cannot show how much of the crystal.

### D-09: torque changes at 18 K

**Check.** Fig. 3c: τ is flat near 0.1 a.u. above ≈ 18 K and rises sharply below it (log axis; kink at 18 ± 0.5 K). Coincides with the other onsets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3c shows the kink at 18 K.

### D-10: hysteresis loops demonstrate vortex pinning

**Claim (verbatim).** "Pronounced hysteresis loops revealed by magnetization and torque magnetometry demonstrate the occurrence of vortex pinning." (Abstract)

**Internal evidence.** The M(H) loop at 2 K (Fig. 3b) is antisymmetric, negative on the virgin curve, with ΔM ≈ 2.7 emu/g at zero field and still ≈ 1.4 emu/g at ±0.4 T. The torque loops (Fig. 3c inset, 3d) have amplitudes ≈ ±140 a.u. at 5 K, ±48 at 10 K, ±8 at 15 K and ≈ ±0.3 or less at 25 K (readings ± 20%), so the width falls by more than two orders of magnitude from 5 to 25 K. At 25 K a small opening is still visible out to ≈ 0.5 T (Fig. 3d), while the caption says the hysteresis "vanishes" at 25 K and the text says "significantly suppressed"; a residual loop above the 18 K onset could be fluctuation or a minor higher-Tc or magnetic component, but it is ≈ 0.2% of the 5 K amplitude and does not affect the claim. A ferromagnetic impurity such as Ni metal (which the reduction can produce) would give same-sign saturating loops, not this shape. The loops are consistent with the 26% ZFC shielding and the Cp anomaly in the same temperature range.

**Literature.** Irreversible magnetization with a Bean-like shape is the standard signature of flux pinning; [C-003] lists ferromagnetic Ni among possible secondary phases in reduced nickelates, which the loop shape excludes in these samples.

**Alternatives.** Pinning could be intergranular (between cracked pieces); that would still be vortex pinning in a superconducting network, as the claim says. Ferromagnetic Ni is excluded by sign and shape; a spin-glass-like loop would not have this shape or temperature dependence.

**Standard practice.** An irreversible loop plus a diamagnetic virgin curve plus disappearance above Tc (P-6, P-8). All present.

**Strongest reading.** The crystals show vortex pinning below ≈ 18 K. The claim says no more.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c, 3d
- **Summary:** The sign, shape and temperature dependence of both loops are those of pinned vortices.

### D-11: "bulk superconductivity developed ... in La6Ni5O12 single crystals"

**Claim (verbatim).** "we conclude that the bulk superconductivity developed below this temperature in La6Ni5O12 single crystals" (p. 6)

**Internal evidence.** The magnetic data show a common onset of 18 K in four measurements (D-01, D-04, D-08, D-09) and ≈ 26% shielding of a set of seven crystals. They do not show that the superconductivity is a bulk property of the crystals: the FC (Meissner) signal in Fig. 3a stays positive, falling from +0.073 at 18 K to +0.022 at 2 K, about 5% of the ZFC change; strong pinning accounts for a small FC signal, as does a minority volume. No normal-state extrapolation is subtracted. The only thermodynamic evidence is the specific heat, measured on a pellet and not on these crystals. The samples were pieces picked from cracked product.

**Literature.** C-010 reports FC and ZFC at 10 Oe on crystals, with shielding above 60% for an n = 4 compound, which shows what a fuller crystal-based demonstration would look like.

**Alternatives.** Superconductivity in a minority phase or a shell of each crystal.

**Standard practice.** A bulk claim for crystals needs a volume measure on the crystals (P-13, P-20).

**Strongest reading.** The crystals superconduct below ≈ 18 K, with about a quarter of the volume shielding; thermodynamic evidence for bulk superconductivity is for the pellet (E-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b, 3c; C-010
- **Would settle it:** a specific-heat anomaly or low-field FC and ZFC curves with demagnetization correction on single crystals.
- **Summary:** Magnetic data show superconductivity with ≈ 25% shielding in the crystals; "bulk" in the sense of the crystals needs a volume-calibrated measure.

### D-12: 310 °C torque (Extended Data Fig. 7)

**Check.** The evidence is only in Extended Data Fig. 7, not supplied. Fig. 2c shows a resistive drop near 18 K in the 310 °C crystal S2, so the statement is plausible but unchecked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** Extended Data Fig. 7.
- **Summary:** The torque of the 310 °C sample is only in the Extended Data.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-04, D-08, D-11 (F-01)
- Registry changes made in this phase: none
