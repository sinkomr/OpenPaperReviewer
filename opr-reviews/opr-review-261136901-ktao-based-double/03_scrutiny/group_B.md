# Group B: Single quantum dot S1

Passages re-read: pp. 3–5, p. 8 (first paragraph of Discussion); Fig. 1 (viewed at 100 and 250 dpi), Fig. S2, Table S1.

### B-01: "well-resolved Coulomb diamonds" in a single dot

**Claim (verbatim).** "A single quantum dot shows well-resolved Coulomb diamonds" (Abstract; Fig. 1)

**Internal evidence.** Fig. 1c (0 T, 20 mK) shows a blockaded region around VSD = 0 whose edges zigzag along VBG between ~186 and ~198 V; Fig. S2 (187–193 V) shows two to three diamond shapes per panel. Table S1 gives EC = 0.45–1.0 meV and a back-gate lever arm α ≈ 5–8 × 10⁻⁴, which predicts a diamond period in VBG of e/Cg ≈ 0.84–1.32 V (reviewer's calculation from Cg = 0.12–0.19 aF), consistent with the shapes in Fig. S2. However: (i) the diamonds do not close at lower VBG, where a zero-bias gap of roughly ±2 mV remains at the degeneracy points (Fig. 1a, solid trace; text p. 3); (ii) EC varies by a factor of ~2.2 between consecutive diamonds (Table S1, D1 0.997 meV vs D4 0.451 meV); (iii) the map contains many additional lines inside and outside the diamonds. The paper's own explanation of the gap (B-07) is a second, accidental dot in series, i.e. transport not through a single dot alone. No temperature dependence and no extraction of tunnel coupling is shown (P-15, P-17).

**Literature.** T-QUANTUM-TRANSPORT item 6 and its benchmark [C-010] give the usual signs of a single dot: regular, closing diamonds, charging energy, lever arm and level spacing extracted. Diamonds that do not close, with extra lines, are commonly read as series dots or lead resonances; the LAO/STO dot in [24] attributes some extra lines to "resonances in the low-dimensional leads" [C-006].

**Alternatives.** Series double dot (accidental dot, as the paper itself proposes), disorder-induced multiple dots in the channel, or lead resonances. Nothing in the paper excludes them; the closing of the diamonds at higher VBG is consistent with a second barrier becoming transparent.

**Standard practice.** Regular, closing diamonds, temperature dependence of peak width, and stated EC, α and level spacing (P-15). EC and α are given (Table S1) without uncertainties (P-14).

**Strongest reading.** Device S1 shows Coulomb blockade with diamond-like blockaded regions (EC ≈ 0.45–1.0 meV) that close only at the higher back-gate voltages; at lower back-gate voltage a zero-bias gap remains, and the paper's own interpretation places a second dot in series. "Well-resolved diamonds of a single dot" holds only for the upper part of the range shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, c; Fig. S2; Table S1; Discussion p. 8; C-010; C-006
- **Would settle it:** a stability diagram of S1 versus a side gate and the back gate, showing whether a second set of charge transitions (the accidental dot) is present, plus temperature dependence of the Coulomb peaks.

### B-02: zero-bias gap that shrinks with back-gate voltage

**Check.** Fig. 1a shows near-zero conductance from about −2 to +2 mV at VBG = 189.44 V and a narrower suppressed window at 190.52 V; Fig. 1c shows the dark region narrowing towards higher VBG. The observation is shown as described; no gap values or uncertainties are given (P-14).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: lines outside the diamonds are excited states

**Check.** Lines parallel to the diamond edges outside the blockaded region are the standard signature of first-order tunneling through excited states [C-010]. Level spacings are not extracted, and lead resonances (as noted in [C-006]) would look similar; the attribution is the ordinary one and is reasonable.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: lines inside the diamonds from cotunneling-populated excited states [52]

**Claim (verbatim).** "Cotunneling alone does not produce lines parallel to the diamond edges inside the diamonds. These lines are instead consistent with first-order tunneling through an excited state that has been populated by inelastic cotunneling [52]." (p. 5)

**Internal evidence.** Fig. 1a marks inelastic-cotunneling onsets (squares, |eVSD| = Δ(N)) and first-order onsets (circles) on two line cuts; Fig. 1b gives the energy diagram. The gate-independence of the inelastic onsets is not shown in a cut along VBG, and Δ(N) values are not given.

**Literature.** Schleser et al. report, in a few-electron GaAs dot, diagonal lines inside the diamonds parallel to the edges, explained by "sequential tunneling through the dot, occuring after it has been excited by an inelastic cotunneling process" [C-003]. The paper uses [52] for exactly this, and the first sentence matches [52]'s argument that elastic and inelastic cotunneling give horizontal (constant-bias) features.

**Alternatives.** Resonances in the leads [C-006] or the accidental series dot the paper itself proposes (B-07) could also produce lines inside the diamonds. Nothing excludes them, but the claim is stated as consistency, not identification.

**Standard practice.** In [52] the internal lines join horizontal inelastic-cotunneling thresholds that match excited states seen outside the diamonds; showing that correspondence would strengthen the attribution (optional).

**Strongest reading.** The claim as written ("consistent with") holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, b; C-003

### B-05: no diamond-doubling transition up to 18 T

**Check.** Fig. S2 shows S1 at 0, 2, 6, 10, 14 and 18 T; the diamond pattern looks the same at all fields and no doubling of the diamond count appears. In the LAO/STO negative-U dot the pairing gap "has closed at By=2 T" and new diamonds emerge above it [C-006], so a pairing transition in a comparable field range would have been visible. The panels are small and low-resolution, so subtle changes cannot be judged.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: pairing absent or below resolution; not generic

**Check.** The statement is hedged ("either … or …", "may not be") and follows from B-05 plus the persistence of the zero-bias gap to 18 T (Fig. S2), which is unlike the field-closing pairing gap in [C-006]. It rests on one device of one orientation; "resolution" is not quantified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: zero-bias gap from an accidental series dot

**Claim (verbatim).** "The zero-bias gap in the single-dot devices can instead arise from a small accidental dot in series with the main dot." (p. 8)

**Internal evidence.** Argued only. The gap persists from 0 to 18 T (Fig. S2), which argues against a pairing or superconducting-lead origin, and closes at higher VBG (Fig. 1c), which the paper reads as the accidental dot merging with a lead. No second family of transitions with a different gate coupling is shown for S1, and no other gate was swept for S1. The gap magnitude (~2 mV) is far above a superconducting-lead gap expected for Tc ≤ 0.25 K (4Δ ≈ 0.15 meV, reviewer's estimate with Δ = 1.76 kBTc), so superconducting leads are excluded by size and by the field range, although the paper does not discuss this.

**Literature.** Series dots giving non-closing diamonds is an ordinary mechanism (van der Wiel et al. [C-009], double dots in series conduct only where both are degenerate).

**Alternatives.** Coulomb gap of a disordered lead or barrier region; multiple dots in series. Not distinguished.

**Standard practice.** A second gate sweep showing the accidental dot's own transitions (P-7).

**Strongest reading.** An accidental series dot is a plausible explanation consistent with the field independence and gate dependence of the gap; it is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 1c; Fig. S2
- **Would settle it:** a two-gate stability map of S1 showing a second line family with a different lever-arm ratio.

### B-08: Coulomb-diamond parameters (Table S1)

**Check.** Recomputed: CΣ = e/EC gives 160.7, 248.0, 222.8, 355.2 aF (agrees); α = Cg/CΣ gives 7.55, 5.56, 8.17, 5.37 × 10⁻⁴ (agrees). Cs + Cd + Cg equals CΣ within 0.2 aF for D2–D4 but gives 161.82 aF for D1 against 160.70 aF listed (0.7 % mismatch). No uncertainties are given (P-14), and the extraction procedure is not described (P-2). The values are internally consistent apart from the D1 row.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (F-01, F-07), B-07 (bears on alternatives for D-02 and E-02)
- Registry changes made in this phase: none
