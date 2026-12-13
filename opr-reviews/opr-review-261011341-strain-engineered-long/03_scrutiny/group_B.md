# Group B: Junction transport

Re-read: p.3 left (device paragraph), p.3 right – p.4 left, Fig. 3(a)–(c) and caption (page rendered at 250 and 400 dpi; panels cropped and enlarged).

### B-01: device description

**Check.** Fig. 3(a) shows five Nb strips across a CrSb channel. Using the 0.5 µm scale bar (≈ 165 px in a 400-dpi crop), the dark gaps between neighbouring strips measure ≈ 0.12–0.14 µm, consistent with 150 nm, and the channel between the orange lines is ≈ 1.1 µm wide (the width is not stated in the paper, P-25). The image carries extensive overlays (dotted and dashed lines, light bands between strips) that make it hard to see where the CrSb ends; no unannotated SEM is shown (P-15). Current is applied across the outer electrodes and voltage sensed across one inner gap, which is a proper four-terminal arrangement for one junction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: zero resistance below ≈ 0.55 K in the strained device

**Check.** Fig. 3(b) (red, left axis) shows R ≈ 0.27 Ω from 0.6 to 1.0 K and a sharp drop to a value scattering around 0 (within about ±0.02 Ω, i.e. < 10% of R_N) below ≈ 0.55 K. The residual and the criterion for "0.55 K" are not stated (P-21, P-22), and the lock-in excitation is not given (P-24), but the drop to zero within the scatter is plain.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: dissipationless supercurrent across 150 nm of CrSb

**Claim (verbatim).** "We observe a dissipationless supercurrent across a lateral spacer distance of 150 nm in a CrSb-based Josephson junction" (Abstract)

**Internal evidence.** Zero resistance (B-02) and I–V curves with a zero-voltage branch up to ≈ ±42 µA at 250 mK (B-06) are shown for one device. Three things in the paper's own data bear on whether the supercurrent flows through 150 nm of CrSb:
1. *Normal-state resistance.* With the channel width read from Fig. 3(a) (≈ 1.1 µm), L = 150 nm and t = 10 nm, R_N ≈ 0.27 Ω corresponds to ρ = R·W·t/L ≈ 0.27 × 1.1 µm × 10 nm / 150 nm ≈ 2 µΩ cm. That equals the lowest residual resistivity reported for bulk CrSb single crystals, 2.08 µΩ cm [C-003], in a 10 nm film. The pristine device's ≈ 9 Ω (1 K) corresponds to ≈ 65 µΩ cm. Either the strained film is as clean as the best bulk crystals, or the current is not confined to the drawn channel, or a parallel path is present. The paper gives no film resistivity to decide (P-25).
2. *A transition at the same temperature in the control.* The pristine device (Fig. 3(b), right axis) also drops in a step near 0.56–0.6 K, from ≈ 4.5 to ≈ 3 Ω, and keeps falling with cooling. A step at the same temperature in both devices suggests a common superconducting element with Tc ≈ 0.55–0.6 K, rather than a proximity effect whose onset would depend on each junction's Thouless energy. Nb itself has Tc ~ 9 K. Adhesion or capping layers are not described (P-23).
3. *Fig. 4 is inconsistent with Fig. 3* (C-05): at 250 mK Fig. 4 shows Ic ≈ 7 µA and dV/dI ≈ 12–25 Ω outside the superconducting region, against Ic ≈ 42 µA and R_N ≈ 0.3–0.4 Ω in Fig. 3.

**Literature.** A proximity supercurrent through CrSb has been reported before, over 2 µm, between In leads on bulk CrSb flakes, and attributed to surface states [C-005]. So supercurrent through CrSb at this length scale is not unexpected.

**Alternatives.** (a) Supercurrent through CrSb (claimed). (b) A parallel conducting path (Nb residue at the gap, film outside the drawn channel) — not excluded; the low R_N points this way. (c) A superconducting element other than Nb with Tc ≈ 0.55 K in the current path — not excluded; the coincident step in the pristine device points this way. (d) Surface-state conduction in CrSb [C-005] — would still be "through CrSb", but not through the bulk film.

**Standard practice.** Several devices and lengths (P-30, P-31), film resistivity from a Hall bar of the same film (P-25), and fabrication details including any adhesion layer (P-23).

**Strongest reading.** One Nb/CrSb/Nb device shows zero resistance and a switching current of ≈ 40 µA below ≈ 0.55 K. That this supercurrent is carried across 150 nm of the CrSb film is plausible but not established, given the unusually low normal resistance, the coincident transition in the control device and the mismatch with Fig. 4.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Fig. 3(b), Fig. 3(c), Fig. 4; C-003; C-005
- **Would settle it:** Ic and R_N for a series of junction lengths on one film, with the film's sheet resistance from a Hall bar and a full description of the Nb stack

### B-04: pristine junction shows no zero resistance

**Check.** Fig. 3(b) (black, right axis) never reaches zero: it falls from ≈ 9 Ω at 1 K to ≈ 2–2.5 Ω at 0.26 K, with steps near 0.56–0.6 K and 0.8–0.95 K. The statement holds; the steps are not discussed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: pristine device rules out conventional conduction or pinholes

**Claim (verbatim).** "The absence of supercurrent in pristine CrSb with the same junction geometry rules out conventional metallic conduction or pinhole-mediated transport as the origin of the observed zero-resistance state." (p.3 right)

**Internal evidence.** The control is one device. Its normal resistance (≈ 9 Ω) is about 30 times that of the strained device (≈ 0.27 Ω), so it differs in more than strain: film resistivity, interface transparency or effective width. A junction with 30× higher resistance can lack a supercurrent for ordinary reasons (lower IcRn at fixed Thouless energy, poorer interfaces). The control also shows a step at the same temperature as the strained transition (B-04), which the paper does not explain. "Conventional metallic conduction" is how any S–N–S proximity supercurrent flows; a single failed device does not exclude it.

**Literature.** In comparable work, controls are matched in resistance and geometry and combined with a length series: e.g. [10] compares a chiral AFM with a collinear AFM (IrMn) and extracts a decay length from several separations [C-001].

**Alternatives.** Ordinary singlet proximity through a lower-resistance film; device-to-device variation; a parallel path present in one device and not the other. Nothing in the paper separates these from the claimed one.

**Standard practice.** Matched control (P-7, P-34), replication (P-17, P-30).

**Strongest reading.** One device made from a film called pristine, with much higher normal resistance, did not reach zero resistance. This does not rule out conventional proximity or a parallel path.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); p.3 right; C-001
- **Would settle it:** several pristine and strained junctions of equal normal resistance and length, measured in the same cooldown

### B-06: Josephson-like I–V, Ic decreasing with temperature

**Check.** Fig. 3(c) shows zero-voltage branches up to ≈ ±42 µA at 250 mK shrinking with temperature, and a linear normal branch of slope ≈ 0.4 Ω (≈ 24 µV at 60 µA), consistent with R_N in Fig. 3(b) to within the difference between dc and lock-in measurements. The colour scale suggests that some intermediate curves (orange, nominally ≈ 0.6–0.7 K) still have zero-voltage branches of 10–25 µA, whereas Fig. 3(b) shows full normal resistance above ≈ 0.6 K; the temperature of each curve is not labelled, so this cannot be decided (Q-16). The statement as written holds for the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05 (for D-04, E-01, F-01)
- Registry changes made in this phase: none
