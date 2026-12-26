# Phase 3: Group A, Magnetic stacks (VSM and FMR)

### A-01: Two-step reversal

**Claim (verbatim).** "The seven layers reverse in two steps, with two layers switching independently and the remaining five collectively" (§2.1, p. 3; Fig. 1a caption)

**Internal evidence.** Fig. 1a shows two steps on each branch, so "two steps" holds. The small step runs from M/Ms ≈ 0.96 to 0.68 (descending) and 0.66 to 0.96 (ascending), read ±0.03. Height 0.28–0.30 of a full swing of 1.92 is 0.15 of the moment. One of seven equal layers is 0.14; two would be 0.29 and give a step of 0.55.

**Literature.** None needed.

**Alternatives.** Each branch has its own small step, which may be how "two" arose; both have the one-layer height and are consistent with one layer with its own loop (switching near -26 and +1 Oe). Partial rotation instead of reversal is not excluded.

**Standard practice.** Figure and text should agree (P-17).

**Strongest reading.** One layer's worth of moment switches apart from the other six.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** The step height in M/Ms, or a minor loop of the separate step.
- **Summary:** The small step is about 1/7 of the loop height, which is one layer, not two.

### A-02: Zero-field alignment

**Claim (verbatim).** "All seven layers are aligned parallel at zero bias field, confirming that the magnetic annealing process established the intended magnetic configuration, with no layer pinned in the opposite direction." (§2.1, p. 3–4)

**Internal evidence.** On the descending branch M/Ms at H = 0 is about 0.96. On the ascending branch it is about 0.68 until a step at 0 to +2 Oe, so one layer's worth of moment is antiparallel at zero field. The same layer's loop is centred near -13 Oe, so it is biased in the intended direction but much more weakly than the rest.

**Literature.** None needed.

**Alternatives.** A field offset in the magnetometer of a few Oe would move the +1 Oe step to negative field; the offset is not stated.

**Standard practice.** State the field history (P-15).

**Strongest reading.** No layer is pinned opposite; the remanent state after positive saturation is parallel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** Loop data near zero field with the field offset stated.
- **Summary:** Holds after positive saturation; after negative saturation one layer is still reversed at zero field.

### A-03: Exchange-bias field of the stack

**Claim (verbatim).** "The present MnIr (12 nm)/FeGaB (60 nm) stack gives H EB = 29 Oe and an interfacial exchange energy density J EB = 188 µJ/m2" (§2.1, p. 4)

**Internal evidence.** The two-branch FMR fit gives 28.2 Oe and the loop gives a comparable average (main step centre near -32 Oe, minor step near -13 Oe, weighted 6:1 ≈ -30 Oe). J = µ0·Ms·t·H = 1.086e6 A/m × 60e-9 m × 2.9e-3 T = 1.89e-4 J/m², which recomputes. But Fig. S1b gives H_EB ≈ 18.7 Oe (±1) for the FeGaB(60 nm)/MnIr(12 nm) bilayer, and S1 says it lies 30 % below 1.6 Oe·µm/t, which is also 18.7 Oe. The stack and the bilayer differ by 50 %, and the paper does not say why.

**Literature.** Not needed.

**Alternatives.** Different deposition run, seed condition or annealing; stray-field coupling in the seven-period stack.

**Standard practice.** One value per quantity or an explanation (P-15); no uncertainty (P-3).

**Strongest reading.** The seven-period stack has a mean loop shift near 29 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1b; §2.1
- **Would settle it:** Loops of bilayer and stack from the same deposition run.
- **Summary:** 29 Oe is a stack average; the supplement gives about 19 Oe for the same bilayer alone.

### A-04: Prior FeGaB exchange bias

**Claim (verbatim).** "exchange bias in FeGaB has been reported only for electric-field-controlled switching, with H EB = 48 Oe in an FeMn (15 nm)/NiFe (2 nm)/FeGaB (14 nm) heterostructure" (§2.1, p. 4)

**Internal evidence.** Asserted by citation.

**Literature.** The abstract of ref. 26 [C-004] confirms electric-field control of exchange bias in FeMn/Ni80Fe20/FeGaB/PZN-PT. It gives no 48 Oe value and layer thicknesses, and cannot show that no other report exists.

**Alternatives.** Not applicable.

**Standard practice.** Priority statements need a search statement.

**Strongest reading.** Exchange bias in an FeGaB-containing heterostructure was reported for electric-field switching.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** The full text of ref. 26.
- **Summary:** Only the abstract of ref. 26 could be read; it confirms the structure type but not 48 Oe or "only".

### A-05: Zero-field FMR of the stacks

**Claim (verbatim).** "MnIr pinning raises the self-biased FMR of FeGaB stacks from 1.85 to 2.70 GHz" (Abstract; §2.1, p. 4)

**Internal evidence.** f0 = γ·sqrt(H(H+4πMs)). NEB: 2.813 MHz/Oe × sqrt(29.0 × 14853 Oe²) = 1.846 GHz. EB: 2.734 × sqrt(61.0 × 16023) = 2.703 GHz. Both recompute. The values are extrapolations: data start near 3–4 GHz and no uncertainty is given. Most of the shift comes from H_EB; H_k,u and 4πMs also differ between the fits. With the VSM anisotropy fields (17 and 46 Oe) the same formula gives about 1.41 and 2.35 GHz, so the size of the values depends on using the FMR-fit fields.

**Literature.** 1.85 GHz equals the self-biased FMR reported for FeGaB in ref. 13 [C-006].

**Alternatives.** None that removes a shift between the two stacks: the branch splitting in Fig. 1c shows a unidirectional field.

**Standard practice.** Fit uncertainties would be expected (P-3); this gap does not change the conclusion.

**Strongest reading.** As written, for unpatterned stacks. It says nothing about released resonators (see C-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, c; C-006
- **Summary:** Kittel fits to the unpatterned stacks give these zero-field values.

### A-06: Damping penalty

**Claim (verbatim).** "at only 7% higher Gilbert damping" (Abstract; §2.1, p. 4–5)

**Internal evidence.** 9.49e-3 / 8.84e-3 = 1.074, which recomputes. The NEB linewidth in Fig. 1d is curved about its fit line (local slopes about 5.2 Oe/GHz at 3–6 GHz and 8 Oe/GHz at 9–12 GHz), so α itself depends on the range. The ratio depends on it much less: from values read off Fig. 1d, e over common ranges, with each film's γ, α(EB)/α(NEB) is about 1.08 over 4–12 GHz and 1.05–1.12 over 4–8 or 8–12 GHz. No uncertainty is quoted and one film of each stack is measured. The linewidth fitted is the full width at half maximum of the form in S5, although called peak-to-peak; the formula used is right for FWHM.

**Literature.** Not needed.

**Alternatives.** Mode overlap or two-magnon curvature in either film.

**Standard practice.** α with fit uncertainty over a common range (P-3, P-10).

**Strongest reading.** As written, for the two films measured and the operating branch: a penalty of a few to about 12 %, with 7 % from the stated fits. An uncertainty should be given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, e
- **Summary:** The penalty stays small (about 5–12 %) over common fit ranges; no uncertainty is quoted.

### A-07: Antiparallel branch state

**Claim (verbatim).** "the near-threefold increase in ∆H 0 shows that this reversal proceeds through a spatially inhomogeneous, multidomain state" (§2.1, p. 5)

**Internal evidence.** ΔH0 is 25.6 Oe against 8.9 Oe (2.9×), which recomputes. The fit uses data from 4 GHz, where Fig. 1c puts the resonance field above about 100 Oe, well beyond the switching fields in Fig. 1a (at most about 40 Oe), so the film is expected to be saturated during these measurements. No domain image is shown for this branch.

**Literature.** Not needed.

**Alternatives.** Dispersion of pinning strength or direction among grains and layers, including the weakly biased layer of A-01, broadens the antiparallel branch without domains.

**Standard practice.** Domain imaging at the measurement field (P-7).

**Strongest reading.** The antiparallel branch has more inhomogeneous broadening.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, c, e
- **Would settle it:** Kerr imaging at the resonance fields, or an angular FMR study.
- **Summary:** Larger inhomogeneous linewidth does not by itself show a multidomain state.

### A-08: Thickness choice

**Check.** Read values 28.5, 41, 32.5, 18.7 Oe give H·t = 0.86, 1.64, 1.63, 1.12 Oe·µm; deficits against 1.6 are 47 % and 30 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The products recompute from the plotted values.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
