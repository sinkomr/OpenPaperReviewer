# Group A: Structure and thermodynamic transitions

### A-01: Crystal structure

**Check.** a = 7.420 Å, c = 3.976 Å and EDS 34.27:33.44:32.30 are consistent with 1:1:1 HoPtSn, and Liu et al. report the same structure type [C-001]. No refinement statistics or uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Lattice constants and composition agree with the known phase; no refinement is tabulated.

### A-02: Layer description

**Claim (verbatim).** "Interestingly, Pt2 atoms form a honeycomb lattice while Sn atoms form triangles" (III.A, p. 7)

**Internal evidence.** The 2c site (1/3, 2/3, 0), called Pt1, has two atoms per cell in the Sn plane and forms a honeycomb. The 1b site (0, 0, 1/2), called Pt2, has one atom per cell in the Ho plane and cannot. The preceding sentence also places "Pt1" at the centre of the distorted Ho hexagon, which is the z = 1/2 (1b) site. Separately, the quoted coordinates and a = 7.420 Å give a shortest in-plane Ho-Ho distance of 3.91 Å, not 3.95 Å; the conclusion that it is shorter than c = 3.976 Å still holds.

**Literature.** Not a literature question.

**Alternatives.** A different origin choice would have to change the quoted coordinates too; the paper gives only one set.

**Standard practice.** Labels and distances should follow from the refined coordinates (P-11).

**Strongest reading.** Pt forms a honeycomb in the Sn plane and sits at hexagon centres in the Ho plane.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: III.A, pp. 6-7, Wyckoff positions; Fig. 1
- **Would settle it:** Swap the Pt1 and Pt2 labels in the text.
- **Summary:** By the paper's own Wyckoff positions the honeycomb is the two-fold Pt1 (2c) site, not Pt2 (1b).

### A-03: Two transitions

**Check.** Anomalies near 7 K and 2.4-2.75 K appear in M(T) (Figs. S2a,b), Cp (Fig. S4) and ρ(T) (Fig. 4a); Liu et al. report 7.3 and 2.4 K [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both transitions appear in M(T), Cp(T) and ρ(T); the numbers depend on the criterion and ramp direction (see A-07).

### A-04: First order at TN2

**Claim (verbatim).** "The lower-temperature transition is accompanied by pronounced thermal and magnetic hysteresis, indicating its first-order character." (Abstract; III.B)

**Internal evidence.** Fig. 3b: ZFC and FC M(T) at 0.01 T split between about 2.3 and 2.9 K. Fig. 3a: Cp has a peak at 2.75 K on heating and none on cooling. Fig. 4a inset: ρ(T) heating and cooling branches differ.

**Literature.** Liu et al. report the same conclusion from susceptibility and resistivity hysteresis [C-001].

**Alternatives.** Thermal lag would hardly give a 0.25 K split in three probes with different sweep conditions; glassy freezing would not give the sharp heating peak in Cp. Sweep rates are not given.

**Standard practice.** The standard relaxation analysis of Cp is unsuited to latent heat [C-006]; the paper does not say how the pulses were analysed (P-17). The claim does not depend on the absolute Cp values there.

**Strongest reading.** The transition is hysteretic and first order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hysteresis in M, Cp and ρ on the same transition.

### A-05: Cp hysteresis width

**Check.** The heating peak is at 2.75 K and the cooling shoulder near 2.45-2.5 K (read ±0.05 K). Relaxation data analysed in the default way are not reliable across a first-order step [C-006], so the width is indicative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The branches separate by about 0.25-0.3 K; how Cp was analysed across the transition is not stated.

### A-06: Second order at TN1

**Check.** Fig. S4a shows a λ-shaped peak at zero field and ZFC and FC coincide at TN1 (Fig. S2a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sharp λ anomaly in Fig. S4 and no hysteresis at TN1 in Fig. S2.

### A-07: Tabulated Néel temperatures

**Claim (verbatim).** "Néel temperatures, TN ; effective magnetic moments, µef f ; and paramagnetic Curie temperatures" (Table I, p. 8)

**Internal evidence.** Fig. S4a (0 T) peaks at 6.8 ± 0.1 K; Fig. S2a (0.1 T) has its maximum at 7.5 K; Fig. S5a gives 7.1 K at 0.05 T; Fig. 5b marks 6.76 K at 0.3 T. TN2 is 2.75 K on heating and about 2.5 K on cooling (Fig. 3). The moments and θp recompute correctly from the fits in Figs. S2c,d.

**Literature.** Liu et al. give 7.3 and 2.4 K [C-001].

**Alternatives.** The maximum of χ(T) of an antiferromagnet need not coincide with the Cp peak, which explains part of the spread.

**Standard practice.** One stated criterion per quantity, with uncertainties.

**Strongest reading.** TN1 is about 6.8-7.3 K depending on the probe; TN2 about 2.5-2.75 K depending on ramp direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. S4a; Fig. S2a; Fig. 5b
- **Would settle it:** State the criterion and give each TN with an uncertainty, preferably from Cp or d(χT)/dT.
- **Summary:** No criterion or uncertainty; the paper's own Cp puts TN1 near 6.8 K and its M(T) maximum near 7.5 K, against 7.3 K.

### A-08: Anisotropy and easy axis

**Check.** Fig. S2f inset: about 8 µB along c above 1 T against 4.8 µB in ab at 7 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** M along c is several times M in ab at low field and saturates only along c.

### A-09: Effective moments

**Check.** Recomputing from the fit lines gives about 9.9 and 11.0 µB, matching Table I and bracketing the free-ion 10.6 µB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear χ⁻¹ with moments near the Ho³⁺ value.

### A-10: Meaning of θp signs

**Claim (verbatim).** "The fitted Curie-Weiss temperatures have opposite signs for the two field orientations (see Table I), indicating that the magnetic interactions are highly direction dependent." (III.B, p. 7)

**Internal evidence.** Δθp = 29 K is computed correctly. The same section attributes χ⁻¹ curvature to crystal-field effects.

**Literature.** For a uniaxial rare-earth ion, B₂⁰ = 10 kB(θab − θc)/[3(2J−1)(2J+3)] [C-004]. With J = 8 and θab − θc = −29 K this gives B₂⁰ ≈ −0.34 K, an ordinary easy-axis value.

**Alternatives.** Single-ion anisotropy alone produces opposite-signed θ values when the average θ is small; here (θc + 2θab)/3 ≈ −1 K. Nothing in the paper excludes it.

**Standard practice.** Crystal-field anisotropy is removed before exchange anisotropy is inferred.

**Strongest reading.** The paramagnetic response is strongly uniaxial, consistent with crystal-field anisotropy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; C-004
- **Would settle it:** Separate the crystal-field part (θab − θc fixes B₂⁰) from exchange, for example with a crystal-field fit or a diluted analogue.
- **Summary:** For Ho³⁺ the θp anisotropy is expected from the single-ion crystal field, so it does not by itself show direction-dependent exchange.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: splits or merges, or none: none
