# Phase 3: Group C: Levitation mechanics

### C-01: we identify stable levitation equilibria within the

**Claim (verbatim).** "we identify stable levitation equilibria within the high-field region." (Abstract)

**Internal evidence.** The mode frequencies on p. 5 are real and positive, and I reproduce them with a flat-surface model (C-03). Fig. 3b,d, however, follow Eq. (1) as printed (C-02). Nothing was levitated. The p. 5 frequencies come from the correct factor, so a stable point exists in the ideal model. The combined FEM points ('Descend') in Fig. 3d stop near a 1.1 mm gap and show no minimum, so the FEM does not show the equilibrium that p. 8 also attributes to it.

**Literature.** The image method for a magnet above a superconductor is standard [C-006].

**Alternatives.** The frozen image assumes complete flux trapping; high-temperature-annealed, etched Nb may expel part of the flux, giving weaker confinement. The model does not exclude this.

**Standard practice.** Show one consistent potential, lateral and tilt stability, and a dependence on trapped fraction. (P-6, P-10)

**Strongest reading.** An ideal fully pinning surface has a stable equilibrium near the cooling height.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d; p. 5; C-006
- **Would settle it:** Recompute Fig. 3 with the correct prefactor, then test levitation at 1.5 K.
- **Summary:** A stable point follows in an ideal, fully pinning image model; Fig. 3 plots a different potential and the FEM results do not show the equilibrium.

### C-02: The total potential energy of the cavity–magnet system is

**Claim (verbatim).** "The total potential energy of the cavity–magnet system is obtained by summing the frozen-flux, Ufrozen (x, y, z, θ, ϕ), and diamagnetic, Udia (x, y, z, θ, ϕ), image-interaction energies" (p. 4–5; Eqs. (1)–(2), Fig. 3b,d)

**Internal evidence.** Eq. (1) at θ = 0 gives Udia = μ0m²/(16π z'^3), z' = centre height. The induced-image energy is half that, μ0m²/(32π z'^3): integrate F = 3μ0m²/(32π z'^4). The frozen term of Eq. (2), a fixed image, is correct. With Eq. (1) as printed, at gap 0.25 mm and h = 1 mm U = 15.9 µJ, as plotted (≈ 16 µJ); with the correct factor it is 4.6 µJ. As printed, without gravity the minimum is where (z'+h')/z' = 8^(1/4) (gap 1.70 mm for h = 1 mm); with gravity it is at 1.66 mm, and at 0.96 mm for h = 0.5 mm, which is what Fig. 3b shows.

**Literature.** Vinante et al. give U = μ0μ²(1+sin²β)/(64π z³) + mgz (β from horizontal), half of Eq. (1) for a vertical dipole [C-006].

**Alternatives.** A different energy convention cannot explain it: the text's equilibrium 10 µm below h needs the factor 1/2.

**Standard practice.** Check that the net magnetic force vanishes at the cooling position (P-10). (P-7, P-10)

**Strongest reading.** The frozen-image method applies and the p. 5 equilibrium and frequencies are right; the plotted potential, and the FEM comparison made against it (C-06), must be redone.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (1)–(2), Fig. 3b,d; C-006
- **Would settle it:** Replot Fig. 3b–d with Udia halved and compare with the quoted equilibrium.
- **Summary:** Eq. (1) is twice the induced-image energy; Fig. 3b,d use it and put the equilibrium near 1.7 mm, not 1 mm.

### C-03: gives a vertical mode fz = 157 Hz, a lateral mode fx = 53

**Claim (verbatim).** "gives a vertical mode fz = 157 Hz, a lateral mode fx = 53 Hz, and a librational mode fθ = 319 Hz." (p. 5)

**Internal evidence.** My calculation (point dipole, flat surface, correct 1/2 factor, fixed frozen image, I = 2Ma²/5): equilibrium 10 µm below h, fz = 160 Hz, coupled lateral and librational 52 and 317 Hz.

**Literature.** Standard image model [C-006].

**Alternatives.** Stub-edge and wall images could account for the 2% differences.

**Standard practice.** No measurement. (P-7)

**Strongest reading.** As written, within a few percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; C-006
- **Summary:** Independently reproduced: 160, 52 and 317 Hz with a flat-surface fixed-image model.

### C-04: softens fx from its uncoupled value of 106 Hz and stiffens

**Claim (verbatim).** "softens fx from its uncoupled value of 106 Hz and stiffens fθ from 255 Hz" (p. 5)

**Internal evidence.** Diagonalizing a 2×2 block keeps its trace: 106² + 255² = 76 261 Hz², 53² + 319² = 104 570 Hz². With fx = 106 Hz the uncoupled fθ must be 306 Hz; my model gives 111 and 301 Hz.

**Literature.** Not needed.

**Alternatives.** None: the identity holds for any coupling.

**Standard practice.** Check the trace. (P-7)

**Strongest reading.** The coupled values stand; the uncoupled fθ is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Correct the uncoupled values.
- **Summary:** The sum of squared frequencies must be invariant: 106² + 255² ≠ 53² + 319².

### C-05: a magnet field-cooled at a height h above a type-II

**Claim (verbatim).** "a magnet field-cooled at a height h above a type-II superconductor is represented by two effective image sources: a static frozen-flux image and a dynamically varying diamagnetic image." (p. 4; Fig. 3a; Eq. (3))

**Internal evidence.** Eq. (3) equals r² − 3(m̂·r)², which applies when both dipoles share the orientation (θ, φ). A frozen image keeps the cooling orientation. Used as printed, Eq. (3) gives a librational mode near 680 Hz, not 319 Hz, so the numbers were not computed from it (my calculation).

**Literature.** Image method [C-006].

**Alternatives.** None.

**Standard practice.** Write the frozen term with m̂2 fixed. (P-7, P-10)

**Strongest reading.** The described two-image model is right; Eq. (3) is not that model for the frozen term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Would settle it:** Correct Eq. (3).
- **Summary:** Eq. (3) rotates the frozen image with the magnet, which is not a static image.

### C-06: the FEM results agree well with the frozen-image model for

**Claim (verbatim).** "the FEM results agree well with the frozen-image model for separations z > 0.25 mm" (p. 5; Fig. 3d)

**Internal evidence.** Read from Fig. 3d (±1 µJ): at gap 0.27 mm, U_tot line ≈ 14 µJ, FEM 'Descend' ≈ 8.5 µJ; near 0.35 mm, ≈ 10 against 6. The frozen line and FEM Nb points agree, and the diamagnetic points follow the doubled line of C-02. With the 1/2 factor the model total is 3.9 µJ at 0.27 mm and −1.4 µJ at 1 mm, against FEM values of about 8.5 and 0 µJ, so the FEM totals match the corrected model at neither point. Agreement with the plotted line holds only above about 0.6 mm.

**Literature.** Correct image energy is half the plotted diamagnetic line [C-006].

**Alternatives.** Flux flow or finite sphere size could separate model and FEM, but the text excludes deviations above 0.25 mm. The FEM diamagnetic energy may omit the same 1/2; I cannot tell from the paper.

**Standard practice.** State the FEM energy definition, mesh and a force comparison.

**Strongest reading.** FEM and model agree in sign and trend.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-006
- **Would settle it:** Compare forces, not energies, from both methods on one plot.
- **Summary:** At 0.27 mm the plotted model total is about 14 µJ, the FEM point about 8.5 µJ and the corrected model 3.9 µJ.

### C-07: The benchmark has parameters fitted on one test

**Claim (verbatim).** "That formulation has been benchmarked against measured levitation force–displacement curves, including their fieldcooling hysteresis, for magnets above bulk high-Tc superconductors [40], reproducing both the equilibrium position and the loop area without free parameters." (p. 5)

**Internal evidence.** Sole support is [40]. No number on p. 5 other than Fig. 3d depends on it: the mode frequencies come from the image-model stiffness matrix.

**Literature.** Sass et al. state that Test 01 was used to adjust the superconductor properties and give fitted Jc0, n and H0; they use the H-formulation [C-005]. The fitted values were then held for other bulk tests, including field cooling at three heights, with errors up to 13%. Equilibrium position and loop area are not reported as such.

**Alternatives.** H–φ is a variant of the H formulation, so the difference in formulation is small; "without free parameters" holds only for tests after the calibration test.

**Standard practice.** A method transfer to Nb needs its own benchmark.

**Strongest reading.** An H-formulation model with parameters fitted on one test reproduced the other measured bulk HTS forces reasonably well.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Say that parameters were fitted on a calibration test.
- **Summary:** Ref. [40] fits the superconductor parameters on one test, then predicts others; it uses the H formulation and HTS, so "without free parameters" needs that qualification.

### C-08: using Jc (B) for finegrain niobium from measurements in

**Claim (verbatim).** "using Jc (B) for finegrain niobium from measurements in Ref. [32] at 1.5 K." (p. 5)

**Internal evidence.** No Jc(B) values are printed.

**Literature.** Dhavale et al. report magnetization between 2 and 8 K for electropolished and low-temperature-baked samples [C-004].

**Alternatives.** An extrapolation to 1.5 K may have been made; it is not stated, and the surface treatment also differs.

**Standard practice.** State the Jc(B) used.

**Strongest reading.** Jc(B) for fine-grain Nb from [32], measured at 2 K and above, used in a 1.5 K simulation; the sentence can be read that way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** State the values and the extrapolation.
- **Summary:** Ref. [32] measured from 2 to 8 K, not at 1.5 K, on electropolished and 120 °C-baked samples.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
