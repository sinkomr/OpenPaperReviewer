# Phase 3: Group C, Multiterminal transport

### C-01: Four-terminal asymmetry

**Claim (verbatim).** "Figure 3(b) shows that, for the single-surface time-reversal-breaking configuration (+m, 0), ∆T (E) is quantized to unity throughout the gap." (Sec. IV, Fig. 3b)

**Internal evidence.** Fig. 3b; Fig. 5a repeats it for three thicknesses. Recomputed on a 24×24×11 device: |ΔT| = 1.0000 at E = 0.05 and 1.0001 at E = 0.3, with the reciprocal part about 10-11. The plateau in Fig. 3b extends to |E| ≈ 0.45, the top gap, beyond the side gap of 0.1.

**Literature.** Method cited to [C-011], not opened.

**Alternatives.** A reciprocal metallic path cancels in the difference.

**Standard practice.** Meets P-3, P-5 and P-7.

**Strongest reading.** As written, for the top-surface gap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 5a
- **Summary:** Reproduced independently on a smaller device.

### C-02: Four mass configurations

**Check.** Recomputed on 16×16×11 at E = 0.05: magnitudes 2.00, 1.00, 0.00, 1.00 with the last opposite in sign to the second, as reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All four reproduce.

### C-03: Hall conductivity under dephasing

**Claim (verbatim).** "As Γϕ increases, all six curves approach e2/h." (Sec. IV, Fig. 4b)

**Internal evidence.** Fig. 4b: all six curves end within reading error of 1 at Γϕ = 1; Fig. 5d extends to 1.2. The reviewer's own calculation with assumed probe geometry (L = Lx/3, two-cell voltage probes) used smaller bars at E = 0.3, Γϕ = 1: σxy = 0.82 (48×24×7), 0.94 (192×24×7), 0.95 (144×48×7), so it rises towards 1 as the bar grows. At Γϕ = 2 it was 0.85 (width 24) and 0.92 (width 48).

**Literature.** The same procedure gives quantized σxy in related models [C-002, C-003].

**Alternatives.** A crossing of 1 rather than a plateau is possible in a finite device: in narrow bars the recomputed σxy falls through 1 as Γϕ rises. The deficit shrinks with width.

**Standard practice.** The plateau is shown only up to Γϕ = 1.2 and for one size per energy (P-13); ρxy is not shown (P-11).

**Strongest reading.** σxy approaches e²/h over the plotted range in the stated device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5d; C-003
- **Summary:** Shown in the figure; reviewer calculation on smaller bars is consistent in trend.

### C-04: Finite longitudinal conductivity

**Check.** Fig. 4c shows the described behaviour. A 48×24×7 recomputation at E = 0.3, Γϕ = 1 gives σxx = 1.40, close to the plotted value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown, and consistent with a recomputation.

### C-05: Conversion from voltages to conductivity

**Claim (verbatim).** "Here Weff = Ly + 2(Lz − 1) − 1 is the width of the unfolded bottom and side conducting sheet." (Sec. IV)

**Internal evidence.** σxy and σxx follow from ρxx, which carries the factor Weff/L, and ρxy (Eq. 13). Neither L, the probe positions and widths, ρxx nor ρxy is given. Inverting Fig. 4 at Γϕ = 1 gives ρxy = σxy/(σxy² + σxx²) ≈ 0.35 h/e² at E = 0.3 and ≈ 0.6 h/e² at E = 0.01: the Hall resistance is not quantized and varies with energy. Using Ly = 80 in place of Weff = 99 in the E = 0.3 values would turn σxy ≈ 1.04 into ≈ 1.3.

**Literature.** A source the paper cites for this regime reports, for its own model, quantized Hall conductivity while the resistivity never quantizes [C-003]. The source cited for the width uses the same formula for gapless side and bottom surfaces [C-002].

**Alternatives.** Here the side facets are gapped for |E| < 0.1 (App. B), yet Weff also serves E = 0.01 and 0.05; Ly would give σxy ≈ 1.15 at E = 0.01. The reviewer's bars favour Weff (E = 0.05, 144×24: 0.88-0.93, against 1.22-1.35 with Ly), so the curves' approach to 1 is not put in doubt.

**Standard practice.** A transport demonstration states the geometry and shows ρxx and ρxy (P-11, P-12).

**Strongest reading.** Weff is the unfolded width where the side facets conduct, and a reasonable effective width below the side gap; the conversion cannot be reproduced from the text.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, App. B, Eq. (13), Fig. 4; C-002; C-003
- **Would settle it:** Give L and the probe geometry, and plot ρxx and ρxy.
- **Summary:** Side facets counted in the width are gapped at some energies; probe spacing is missing and ρxy is not shown.

### C-06: Role of dephasing

**Check.** Consistent with the energy dependence in Fig. 4b and the bottom-only case of Fig. 5d, and with the mechanism in the preprint of [20] [C-003]. It is an interpretation of the numerics, not separately isolated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the data and the cited method.

### C-07: Metallic QAH regime

**Check.** Matches the definition used in the cited work [C-003]. It is a statement about conductivities; see C-05 for the resistivities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from C-03 and C-04 by the cited definition.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
