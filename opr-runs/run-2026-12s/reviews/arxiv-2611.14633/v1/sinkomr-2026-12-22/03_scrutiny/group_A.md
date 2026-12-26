# Group A: Platform and device operating point

### A-01: Single-component Landau levels

**Check.** Cited work and compressibility measurements on monolayer WSe2 [C-008, abstract] report an LL structure with fractional states in the lowest three LLs, consistent with non-degenerate levels. The paper's own data do not test this and do not need to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Non-degenerate Landau levels in monolayer WSe2 are established prior work.

### A-02: Low-resistance contacts

**Claim (verbatim).** "Low-resistance ohmic contacts with hole-doped WSe 2 are made with pre-patterned platinum (Pt) electrodes and a metallic contact gate" (p.3)

The contacts work well enough for lock-in transport. The paper's own numbers give a series resistance R2p − R4p = 312 − 137 = 175 kΩ, more than the interferometer resistance. No contact-by-contact value or ohmicity trace is shown. The stronger form 'low-resistance' is not shown; the contacts are usable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, Bias-divider calibration, p.11
- **Would settle it:** Two-terminal I–V traces and per-contact resistances at 12 T.
- **Summary:** Contacts conduct at 50 mK, but the series resistance is 175 kΩ, which is not low by usual standards.

### A-03: QPC quantization

**Claim (verbatim).** "Well-quantized conductance plateaus (in units of e2/h, see line cuts in Figure 1F) are observed, illustrating the high quality of the gate-defined QPCs" (p.4)

Fig 1F (enlarged): the north trace has flat steps at ≈2.0 and ≈1.0 e²/h. The south trace has steps at ≈2.6, ≈1.85, ≈0.95 and a dip-and-peak near 0.77, so it is not quantized in units of e²/h. Ordinary causes (series resistance in the diagonal geometry, resonances in the constriction) are not discussed. Established: both QPCs pinch off channels step by step; the north QPC is well quantized.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1F
- **Would settle it:** South-QPC traces at several top-gate voltages showing whether the step values move.
- **Summary:** North QPC shows plateaus near 2 and 1 e2/h; south QPC plateaus sit near 2.6, 1.85, 0.95 and 0.77.

### A-04: Filling factor at the operating point

**Claim (verbatim).** "the bulk filling factor to ν = −4 (V TG = −2.1 V)" (p.4)

Right axis of Fig 1D,E at V_TG = −2.1 V: n ≈ 0.90 ± 0.03 ×10¹² cm⁻². Calculation: ν = nh/(eB) = (0.90×10¹⁶ m⁻²)(4.136×10⁻¹⁵ Wb)/(12 T) = 3.1. ν = 4 needs n = 1.16×10¹⁶ m⁻², as the text (p.2) says. The axis slope matches a 17 nm hBN capacitor, so an offset in the axis is the likely explanation if ν = 4 is right, but none is stated. No bulk R_xx or R_xy is shown. Nothing about the AB observation changes if ν were 3; the count of enclosed inner channels would.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D,E right axis
- **Would settle it:** Bulk R_xy and R_xx versus V_TG at 12 T.
- **Summary:** The paper's own density axis gives n ≈ 0.9e12 cm-2 at -2.1 V, which is ν ≈ 3.1 at 12 T, not 4.

### A-05: QPC transmissions during interferometry

**Claim (verbatim).** "The transmission of the outermost edge channel is about TN = 0.65 and TS = 0.91 for the north and south QPC, respectively." (p.4)

**Internal evidence.** The values are read from single-QPC traces (Fig 1F; the dots read ≈0.67 and ≈0.88). The interferometer conductance in the same configuration is 0.14–0.24 e²/h (Fig 2A), and the Methods give R4p ≈ 137 kΩ, i.e. G = (h/e²)/R4p = 25.81/137 = 0.19 e²/h.

**Calculation.** For one edge channel through two scatterers, G/(e²/h) = T_N T_S/(1 + R_N R_S − 2√(R_N R_S) cos φ). With R_N = 0.35, R_S = 0.09: G ranges from 0.43 to 0.87; the incoherent value is 0.61. No phase or dephasing gives 0.19. With three inner channels reflected (as the paper states) nothing else adds to G.

**Literature.** This is the two-path result of [C-005].

**Alternatives.** Cross-talk shifting each QPC when both and the plungers are biased; conductance suppression at the constrictions (G rises with |bias|, Fig 4, and with T, Fig 3A–C); an additional scatterer. None is discussed. Each means the single-QPC values do not describe the interferometer.

**Strongest reading.** Each QPC alone can be set near these transmissions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A; Fig. 4; Methods p.11
- **Would settle it:** Measure each QPC with the other and both plungers at their interferometry voltages, and show that the two transmissions reproduce G.
- **Summary:** Two QPCs with T = 0.65 and 0.91 allow a diagonal conductance of 0.43 to 0.87 e2/h; the measured value is 0.14 to 0.24.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: none
