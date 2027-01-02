# Phase 3: Group E, Oscillation analysis

### E-01: Spacing 1.6 to 1.2 mV

**Claim (verbatim).** "the oscillation spacing is quasi-periodic, varying from approximately 1.6 mV to 1.2 mV as the gate voltage Vg is tuned from –135 V to 70 V." (p. 4)

**Internal evidence.** No spacing of 1.6 or 1.2 mV between successive peaks exists: the main peaks are about 0.2–0.35 mV apart. First-to-last distances are 1.53 mV at −135 V and 1.33 (to 4.06) or 1.82 mV (to 4.55) at 70 V, but these are spans of several peaks. Peaks stay within 0.08 mV from −135 to 0 V and then move inward by about 0.3 mV at 35 and 70 V, with neighbour spacings similar. The paper does not define "spacing", which is why confidence is not High.

**Literature.** None.

**Alternatives.** The authors may have used a selected peak pair; which one is not stated.

**Standard practice.** State the peaks used and the uncertainty (P-2).

**Strongest reading.** The peak set moves inward by about 10 % between 0 and 35 V.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** The definition of the spacing and the peak list used at each gate.
- **Summary:** Successive plotted peaks are about 0.2–0.35 mV apart, not 1.2–1.6 mV, and shift inward by about 0.3 mV with gate.

### E-02: Fermi velocity and its source

**Claim (verbatim).** "Using the Fermi velocity VF ≈ 3 × 105 m/s reported from ARPES measurements [41, 42]" (p. 4)

**Internal evidence.** Imported value.

**Literature.** [42] gives 6×10⁵ and 8×10⁵ m/s for Bi2Te2Se [C-002]. [41] shows the BSTS dispersion without quoting vF in its text; slopes read from its Fig. 2f give about 3–4×10⁵ m/s [C-001]. Ref. [14], cited elsewhere in the paper, does quote about 3×10⁵ m/s [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Cite the source of the number and carry its range into L.

**Strongest reading.** vF ≈ 3×10⁵ m/s is a reasonable surface-state value for BSTS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-005
- **Would settle it:** Correct the citation and state the range used.
- **Summary:** The value is reasonable, but [42] reports 6–8e5 m/s for another compound and [41] states no number.

### E-03: Extracted path lengths

**Claim (verbatim).** "we obtain LN ≈ 138−250 nm and LS ≈ 190−260 nm over the same gate-voltage range." (p. 4)

**Internal evidence.** πħvF/(2eL) = (h/2)vF/(2eL) = hvF/(4eL), so ΔVT and ΔVMR are the same expression. With vF = 3e5 m/s, hvF/4e = (6.626e-34 J s × 3e5 m/s)/(4 × 1.602e-19 C) = 3.10e-10 V m. ΔV = 1.6 mV gives L = 194 nm and 1.2 mV gives 259 nm. The quoted LS (190–260 nm) matches; LN (138–250 nm) would need ΔV = 2.25 to 1.24 mV.

**Literature.** The paper attributes the formulas to [37, 40]; these were not opened, and the finding needs only the paper's own expressions.

**Alternatives.** A different vF,N for the normal layer could separate the two, but none is stated.

**Standard practice.** State inputs and propagate them.

**Strongest reading.** Either formula with ΔV = 1.2–1.6 mV gives 194–259 nm. The input spacing itself is disputed (E-01): with the roughly 0.28 mV separation of the plotted peaks, the same formula would give about 1.1 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, the two spacing formulas
- **Would settle it:** The authors' inputs for each length.
- **Summary:** The two formulas are algebraically identical, so LN and LS cannot differ; LN = 138 nm does not follow.

### E-04: McMillan–Rowell dominance

**Claim (verbatim).** "The extracted value of LN is comparable to the BSTS thickness (∼ 150 nm), suggesting that the McMillan–Rowell mechanism plays a more dominant role than Tomasch oscillations." (p. 4)

**Internal evidence.** Both formulas give the same L (E-03), 194–259 nm, 1.3–1.7 times the flake thickness. The Tomasch alternative is better excluded on other grounds the paper does not use: the superconductor is a 30 nm film, far thinner than L_S, unless lateral paths are invoked.

**Literature.** None.

**Alternatives.** Lateral paths of unknown length; non-geometric origins [C-010].

**Standard practice.** A thickness series.

**Strongest reading.** The data do not select between the two mechanisms.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: p. 4
- **Would settle it:** Peak positions for flakes of different thickness.
- **Summary:** The preference rests on LN differing from LS, which the paper's formulas do not allow.

### E-05: Geometric-resonance origin

**Claim (verbatim).** "The oscillatory features observed in the differential conductance dI/dV likely indicate a hybrid regime exhibiting characteristics of both McMillan–Rowell and Tomasch oscillations." (p. 4)

**Internal evidence.** At 1.7 K, 3.5 kBT/e = 3.5 × 8.617e-5 V/K × 1.7 K = 0.51 mV. Measured FWHM: 0.046–0.14 mV, mostly below 0.09 mV. A conductance feature set by quasiparticle energy is convolved with the derivative of the Fermi function [C-009]. Bias shared among N series elements would widen the features in total voltage only if each element were thermally limited, giving N × 0.51 mV, which is wider still, not narrower. Lengths from these positions are therefore not established as interference lengths. The peak set also moves from about 2.9 mV at 1.7 K to 2.2 mV at 3 K, whereas a normal-layer McMillan–Rowell spacing should not depend strongly on temperature. The paper itself says a detailed explanation is left for the future.

**Literature.** Current-driven (critical-current) structure at non-ideal contacts is a documented source of sharp features above the gap [C-010], there seen as dips.

**Alternatives.** Current-driven switching in series segments of the granular film or the proximitized surface, local heating, contact or instrumental jumps. None is tested (no current-bias, field or modulation-amplitude data).

**Standard practice.** Plot against current; field dependence; lock-in amplitude (P-5, P-14).

**Strongest reading.** Reproducible sharp nonlinearities of unknown origin that disappear between 3 and 5 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-009; C-010
- **Would settle it:** dV/dI against DC current and perpendicular field, two- and four-terminal.
- **Summary:** The peaks are mostly six to ten times narrower than thermal broadening allows for an energy-resolved resonance at 1.7 K.

### E-06: Tomasch onset voltage

**Claim (verbatim).** "This leads to asymmetric oscillations observed predominantly above the gap (|V | > 2∆)." (p. 4)

**Internal evidence.** From Eq. (1), eVn = sqrt(Δ² + (nπħvF/2LS)²) ≥ Δ, so resonances start just above Δ/e and can lie below 2Δ/e. The paper says "predominantly" above 2Δ, which holds if the level spacing is large compared with Δ; Δ and that condition are not stated.

**Literature.** [37] not opened; the statement is judged against the paper's own equation. The 2Δ threshold applies to two-superconductor junctions, which the paper does not specify.

**Alternatives.** Not applicable.

**Standard practice.** State the junction type.

**Strongest reading.** Tomasch features lie above Δ/e, and mostly above 2Δ/e only when the level spacing exceeds Δ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Would settle it:** State whether the bias drops across one or two superconducting interfaces.
- **Summary:** Eq. (1) sets the threshold at Δ, not 2Δ; "predominantly above 2Δ" needs a condition that is not stated.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
