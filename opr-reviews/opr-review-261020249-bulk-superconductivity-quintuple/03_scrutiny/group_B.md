# Phase 3: Group B — Electrical transport

Passages re-read: p. 4–5, Fig. 2 (viewed at 220 dpi), Methods p. 16.

### B-01: Metallic as-grown La6Ni5O16

**Check.** Fig. 2a (S1, plotted ×1000) is metallic from ~2 to 240 K, ~0.9 mΩ cm at 240 K, with no visible anomaly. One crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: 94 K hysteretic anomaly in the 310 °C crystal

**Check.** Fig. 2b shows a resistivity minimum near 90–94 K followed by a broad maximum, with the cooling and warming curves offset by ~10 K at the maximum; curves at 0–9 T overlap. Hysteresis of this size is ordinary evidence for a first-order transition (P-58), and the paper words it as "indicative". One crystal (S2).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Density-wave-like origin of the 94 K anomaly

**Claim (verbatim).** "its emergence in the incompletely reduced regime is consistent with a density-wave-like instability driven by residual apical oxygen or local oxygen inhomogeneity…" (p. 4)

**Internal evidence.** The anomaly is seen in S2 (310 °C) and not in S1 or S3. The paper itself says "its microscopic origin remains elusive". No order parameter is measured (P-57), and no thermodynamic or diffraction signature at 94 K is shown; Cp is reported only below 30 K.

**Literature.** [33], [34] report density waves in La3Ni2O7 and La4Ni3O10 (records checked; not deep-dived). A later preprint on La5Ni4O10 crystals sees a similar ~90 K anomaly and suggests it "may arise from a partially gapped Fermi surface or from the non-superconducting volume fraction" [C-010].

**Alternatives.** A structural or oxygen-ordering transition in a minority phase, or a transition in an intergrown n ≠ 5 region; the resistivity of S2 (250–500 mΩ cm) is two to three orders above S1, so percolation through a mixed medium could also produce non-monotonic ρ(T). Nothing in the paper excludes these.

**Standard practice.** A density-wave claim normally rests on diffraction or spectroscopy (P-57); here it is offered as consistent, which is how the paper words it.

**Strongest reading.** A hysteretic transition near 94 K appears in a partially reduced crystal; its nature is not identified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2b; C-010
- **Would settle it:** temperature-dependent diffraction or Cp/magnetization through 94 K on 310 °C material.

### B-04: Field response "identifies" the transition as superconducting

**Claim (verbatim).** "The low-temperature resistive transition is systematically suppressed by a magnetic field applied along the c-axis (Fig. 2c). This field response identifies the transition as superconducting." (p. 4–5)

**Internal evidence.** Fig. 2c, f show the drop shifting from ~18 K to ~14 K at 9 T and broadening, as expected for a superconductor. In S2 the resistance stays at ~25 mΩ cm at 0 T (about 9% of the ~280 mΩ cm value at 19 K).

**Literature.** Not needed.

**Alternatives.** A field-suppressed resistive drop alone also occurs for filamentary or minority-phase superconductivity, and in some magnetoresistive transitions; field response is necessary but not sufficient. Here the identification is secured by the zero resistance of S3 (B-05) and the diamagnetism (C-01), not by the field response alone.

**Standard practice.** CL-SUPERCONDUCTIVITY (P-27) asks for field response in every probe; it is present in resistivity and Cp.

**Strongest reading.** The field response is consistent with superconductivity; together with B-05 and C-01 the transition is superconducting.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, f
- **Would settle it:** nothing further is needed for the conclusion; the wording should rest the identification on zero resistance and diamagnetism.

### B-05: Superconducting transition at ~18 K with zero resistance (320 °C)

**Claim (verbatim).** "Annealing at 320 °C yields a metallic normal state followed by a superconducting transition with an onset temperature of approximately 18 K (Fig. 2a, e)." (p. 5)

**Internal evidence.** Fig. 2e (S3): onset ~18 K by the crossing-line construction, zero resistance within the plotted resolution (~0.1 mΩ cm on a 6 mΩ cm scale) below ~16 K; normal state metallic (Fig. 2a). The second 320 °C crystal (S5, Fig. 2f) has the same onset but a residual ~10 mΩ cm at 2 K (~3% of normal state). Normal-state resistivity differs by ~70× between S3 (~4.3 mΩ cm at 19 K) and S5 (~300 mΩ cm), which the paper attributes to cracks. The resolution of the zero (in ohms) and sample dimensions are not stated (P-23, P-40). Onset Tc agrees with magnetization, torque and Cp (C-01, C-08, D-01).

**Literature.** Tc ~18 K is close to the ~13 K onset of Nd6Ni5O12 films [C-001] and within the range of infinite-layer nickelates.

**Alternatives.** A percolating filamentary path can give zero resistance; this is addressed by Cp (D-01) rather than transport. A contact or silver-paste artefact cannot produce a field-dependent transition at the same temperature in several crystals.

**Standard practice.** Zero resistance in one of three crystals shown; the yield is not stated (P-60). Zero within stated resolution and the residual in ohms are missing (P-23), an optional improvement here since the drop is to the noise floor.

**Strongest reading.** At least one 320 °C crystal shows a superconducting transition with onset ~18 K and zero resistance; others show the same onset with a small residual.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, e, f

### B-06: Hc2 ≈ 34.2 T and 41.5 T

**Claim (verbatim).** "yields μ₀Hc2 ≈ 34.2 T for the 310 °C-annealed crystal (Fig. 2d)." and "the corresponding empirical Ginzburg–Landau fit gives μ₀Hc2 ≈ 41.5 T (Fig. 2f, g)." (p. 5)

**Internal evidence.** Data reach 9 T only, covering T/Tc ≳ 0.78 (Fig. 2d, g); the values at T = 0 are extrapolations of the form (1 − t²)/(1 + t²). Check of the formula: at T = 14.2 K, t = 0.78, Hc2 = 41.5 × (1 − 0.608)/(1 + 0.608) = 10.1 T, consistent with the plotted points. The initial slope read from Fig. 2g is about −2.3 T/K, so the WHH orbital estimate 0.69·Tc·|dHc2/dT| ≈ 0.69 × 18.2 × 2.3 ≈ 29 T, and the BCS Pauli limit 1.84 T/K × 18.2 K ≈ 33.5 T. The quoted 41.5 T exceeds both without comment (P-12). Hc2 is taken from the onset, which tends to give the highest values. No uncertainty is given (P-20).

**Literature.** Not needed.

**Alternatives.** The extrapolated value depends on the model chosen; a WHH or Pauli-limited form would give ~29–34 T from the same data.

**Standard practice.** Model choice and its effect on the extrapolated value are not discussed (P-64).

**Strongest reading.** The initial slope is about −2.3 T/K near Tc and Hc2 exceeds 9 T at ~14 K; Hc2(0) is model-dependent and roughly 30–40 T.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, g; Methods p. 16
- **Would settle it:** pulsed-field resistivity to lower temperature, or the values from WHH and Pauli-limited fits with uncertainties.

### B-07: Insulating 330 °C crystal

**Check.** Fig. 2a inset (S4) rises from ~0 to ~7×10^7 mΩ cm on cooling to 2 K, clearly insulating. One crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Narrow annealing window and sensitivity to oxygen stoichiometry

**Claim (verbatim).** "…highlights the exceptional sensitivity of La6Ni5O12 to oxygen stoichiometry" … "Thus, clean superconductivity is stabilized within a narrow annealing-temperature window." (p. 5)

**Internal evidence.** One crystal per temperature is shown at 310 and 330 °C, two at 320 °C; only three temperatures 10 °C apart were tested, and lower temperatures were not. Superconductivity with the same onset occurs at 310 and 320 °C (and in torque at 310 °C, ED Fig. 7, not supplied). The link to oxygen stoichiometry rests on average TGA values whose relation to the measured crystals is not shown (A-07).

**Literature.** Over-reduction damaging bulk 112 material is reported [17] (C-002, read for E-04).

**Alternatives.** Sample-to-sample variation in crack density or reduction kinetics (a ~70× spread in normal-state resistivity is seen at a single temperature) could account for the differences between crystals as much as the temperature does (P-62).

**Standard practice.** Several crystals per condition, with yield, would be needed to define a window (P-16, P-60).

**Strongest reading.** Superconductivity was observed after reduction at 310 and 320 °C and not in the 330 °C crystal measured; the width of the window and its oxygen origin are not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; p. 5 TGA
- **Would settle it:** a series of reduction temperatures with several crystals each, reporting the fraction that superconduct and the oxygen content per batch.

### B-09: Residual resistance due to cracks

**Claim (verbatim).** "…a small non-zero resistance value at low temperatures is often observed even in the 320 °C-annealed samples, which is most likely due to massive cracks formed during the topotactic reaction process" (p. 5)

**Internal evidence.** Cracks are visible in the Fig. 1g inset. No measurement links crack density to residual resistance; the paper elsewhere also attributes the residual to residual apical oxygen or inhomogeneity (p. 5).

**Alternatives.** A non-percolating superconducting fraction (consistent with the 25% fraction in D-04) gives the same residual without cracks.

**Strongest reading.** Cracks are present and are one possible cause of the residual resistance.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 1g inset
- **Would settle it:** residual resistance against measured crack density or against crystal size, or a contact configuration that avoids visible cracks.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
