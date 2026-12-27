# Group C: Saturation magnetization and dead layer

### C-01: M_S against thickness

**Check.** Figs. 6a, 7a and Table 1 show the stated rise. For the 4 nm stack at 175 K, Table 1 gives 863 emu/cc (as does Fig. 6a, about 860), but Fig. 7a reads 811 ± 5: one of them needs correcting. The trend is unaffected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The rise from about 550 to 1250 emu/cc is shown; the 4 nm value differs by 6% between Fig. 7a and Table 1.

### C-02: M_0 agrees with bulk

**Check.** A straight-line fit of M_S·t_Co to t_Co with the values read from Fig. 7a at 300 K gives M_0 = 1431 emu/cc; with the 4 nm point of the inset (Fig. 7c, about 857 emu/cc) it gives 1422, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Refitting the plotted values gives 1422-1431 emu/cc, within the bulk range quoted.

### C-03: temperature trend of the dead layer

**Claim (verbatim).** "A small but systematic increase in δ of ∼0.768 nm at 175K to 0.778 nm at 380K is observed" (Sec. 3.2.1, p. 7)

**Internal evidence.** The change is 0.01 nm, a twentieth of an atomic layer, with no uncertainty. In a refit of the four points, residuals reach about 600 (10⁻⁷ emu/cm²), which is 600/1422 = 0.4 nm of Co, forty times the claimed change.

**Literature.** Not needed.

**Alternatives.** A slightly different temperature dependence of M_S in one stack moves the intercept by this much; the 2 nm stack alone changes by 11%.

**Standard practice.** P-18, P-20.

**Strongest reading.** δ is constant within the precision of the fit. The conclusion says "temperature-independent", which is what the data support.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b, c, p. 7
- **Would settle it:** Fit uncertainties on δ.
- **Summary:** The 0.01 nm trend is far smaller than the 0.4 nm scatter of the fit it comes from.

### C-04: total inactive Co

**Claim (verbatim).** "Each stack thus contains tin ≈ 2 × 0.75 + 1.1 = 2.6 nm of inactive Co" (Sec. 3.2.1, p. 7)

**Internal evidence.** Eq. 2, M_S = M_0(1 − 2δ/t_Co), says that each nominal Co layer of thickness t_Co loses 2δ. A refit of the 300 K values (Fig. 7a, with the 4 nm point as plotted in Fig. 7c) reproduces the paper's M_0 (1422 emu/cc) and δ (0.77 nm) with Eq. 2 as printed; the Table 1 values at 175 K give 1434 and 0.76, without any oxide term. With two Co layers the total loss is then 2 × 2δ = 4 × 0.77 = 3.1 nm. The paper instead counts δ once per Co/Ir interface (1.5 nm) and adds 1.1 nm of oxide, giving 2.6 nm. The caption of Fig. 7b says the fits were made "with tox = 1.1 nm", but doing so would give 2δ + 1.1 = 3.1, so δ = 1.0 nm, not 0.77.

**Literature.** The paper takes the equation from a study of Si/Ni multilayers [14] (record only, C-013, unverified). Its 2δ term describes a magnetic layer with two like interfaces. Here each Co layer has one Co/Ir interface.

**Alternatives.** None needed; this is arithmetic.

**Standard practice.** P-4, P-22.

**Strongest reading.** The fit gives about 3.1 nm in total per stack, with no information on where it lies.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 2 and Fig. 7, p. 7; Table 1
- **Would settle it:** Fit M_S = M_0[1 − (2δ + t_ox)/(2t_Co)] and report δ with its uncertainty.
- **Summary:** The paper's own fit, applied to two layers, gives 3.1 nm of inactive Co per stack, not 2.6 nm; the quoted δ comes from an equation without the oxide.

### C-05: constant inactive thickness

**Claim (verbatim).** "this removes a nearly constant, temperature-independent thickness of magnetic Co from each stack" (Conclusion, p. 10)

**Internal evidence.** The missing Co in each stack is 2t_Co(1 − M_S/M_0). With Table 1 at 175 K and M_0 = 1422 emu/cc: 2 nm, 4 × (1 − 0.392) = 2.4 nm; 4 nm, 8 × (1 − 0.607) = 3.1 nm; 6 nm, 12 × (1 − 0.676) = 3.9 nm; 10 nm, 20 × (1 − 0.881) = 2.4 nm. The text (p. 7) reports only the two that agree, the 2 and 10 nm stacks. Put the other way, 2.6 nm predicts 960 and 1114 emu/cc for the 4 and 6 nm stacks; the paper measures 863 and 961.

**Literature.** Not needed.

**Alternatives.** Layer thicknesses that differ from nominal, as XRR indicates (A-05); moment calibration.

**Standard practice.** P-19: the comparison for all four stacks should be shown.

**Strongest reading.** Every stack lacks 2-4 nm of magnetic Co, nearly independent of temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, p. 11; Sec. 3.2.1, p. 7
- **Would settle it:** Moment per area against XRR-fitted Co thickness for all stacks.
- **Summary:** Table 1 gives 2.4, 3.1, 3.9 and 2.4 nm of missing Co for the four stacks; the text cites only the 2 and 10 nm stacks.

### C-06: magnetic asymmetry of 1.1 nm

**Claim (verbatim).** "making the top layer's magnetic thickness about 1.1 nm smaller than the bottom layer's" (Abstract)

**Internal evidence.** No measurement separates the layers. The 1.1 nm is the XPS estimate from the 10 nm stack (B-03), carried to all stacks (B-05), with the Co/Ir losses taken as equal and the Si/Co loss taken as zero (A-08). The magnetometry adds no check, because it gives a sum that is neither 2.6 nm nor constant (C-04, C-05). If the 0.5-1.3 nm that the 4 and 6 nm stacks lack beyond 2.6 nm sits in the bottom layer, the asymmetry there falls to about 0.6 nm or changes sign.

**Literature.** A dead layer of 2.1 monolayers, about 0.4 nm, is reported at the Co/Si(111) interface at 300 K [C-010]; that alone would reduce the difference to about 0.7 nm.

**Alternatives.** Loss at Si/Co; different intermixing for Co on Ir and Ir on Co.

**Standard practice.** P-11, P-27. A layer-resolved probe is the usual evidence; a capped stack would isolate the oxide's share.

**Strongest reading.** In the 10 nm stack the surface oxide removes about 1.1 nm of Co from the top layer and from no other place. That is a real source of asymmetry. The net difference between the layers is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.3, p. 4; Table 1; Introduction, p. 1; C-010
- **Would settle it:** Polarized neutron reflectometry of the 4 nm stack, or M_S of a capped series beside the uncapped one.
- **Summary:** The oxide consumes about 1.1 nm of the top layer in the 10 nm stack; the net difference between layers was not measured and assumes no loss at the Si interface.

### C-07: top layer of the 2 nm stack

**Claim (verbatim).** "less than one monolayer of magnetic Co (about 0.15 nm) remains in the top layer" (Sec. 3.2.1, p. 7)

**Internal evidence.** The value is 2 − 0.75 − 1.1 nm. Each input is uncertain by tenths of a nanometre (B-03, C-04), so the remainder is between zero and about 0.6 nm.

**Literature.** Not needed.

**Alternatives.** The XRR total for this stack exceeds nominal by 2.1 nm, of which the oxide explains 0.9 nm (A-05); more Co than nominal may remain.

**Standard practice.** P-22.

**Strongest reading.** The top layer of the 2 nm stack holds little magnetic Co, if the nominal thickness is right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 3 inset
- **Would settle it:** XPS of the 2 nm stack.
- **Summary:** The top layer is probably thin, but 0.15 nm is a small difference between estimates that are each uncertain by more than that.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
