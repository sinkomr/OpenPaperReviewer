# Phase 3: Group A: Methods, samples and calibration

### A-01: Fringe field proportional to magnetization

**Claim (verbatim).** "∆B is proportional to the change in total magnetization with a constant of proportionality that depends on the tip position and sample geometry" (p. 2)

Magnetostatics makes ΔB linear in M for a fixed spatial pattern, and the text states that condition. Fig. E2 reproduces measured maps with fitted magnetization. An order-of-magnitude check: a strip of half-width 1 µm carrying M = 1×10^12 µB cm^-2 (edge current M = 9.3×10^-8 A) gives B = (µ0 M/π)·(w/2)/(h^2+(w/2)^2) ≈ 3.7×10^-14 T m × 1×10^-6 m/(1.1×10^-12 m^2) ≈ 33 nT at h = 0.35 µm, the same order as the 45 nT plateau of Fig. 4e. No uncertainty is given for the constant (Topic 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. E2
- **Summary:** Linear magnetostatics for a fixed domain pattern, which the text states as the condition.

### A-02: Spin moments pinned out of plane

**Claim (verbatim).** "spin moments remain pinned out-of-plane, even in very low orbital magnetic moment states where spin magnetization dominates" (Methods, p. 13)

**Internal evidence.** Fig. E10a,b shows that out-of-plane and in-plane moments give visibly different patterns in 6L-1.

**Literature.** Ref. [31] reports λ ≈ 46-50 µeV [C-014]. The Zeeman energy of one µB at 40 mT is 5.79×10^-5 eV/T × 0.040 T = 2.3 µeV (4.6 µeV between opposite spins), about a tenth of λ.

**Alternatives.** A valley-unpolarized spin-polarized state has in-plane spins; that is the state the argument excludes.

**Standard practice.** Transfer from trilayer to other layer numbers is assumed (P-14); this is reasonable because the coupling is intrinsic to graphene.

**Strongest reading.** As written, for valley-polarized states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-014; paper: Fig. E10a,b
- **Summary:** Ref. [31] reports intrinsic spin-orbit coupling of about 50 µeV, ten times the Zeeman energy at 40 mT.

### A-03: Superconductivity unaffected by the square wave

**Claim (verbatim).** "the square-wave gate oscillation does not cause sufficient heating to affect the superconducting state" (Fig. S4 caption)

**Internal evidence.** Fig. S4b compares R_xx with and without a square wave at D = 1.02 V/nm; the traces agree within a noise the caption calls increased.

**Literature.** Not a literature question.

**Alternatives.** The amplitude used in this test is not stated. The ΔB data use swings from δV_BG = -0.15 V (Fig. 2e) to +2 V and 5 V (Fig. 4). Page 7 suggests that transient heating from the gate modulation drives thermal domain reversal, which is in tension with a general statement of no effect.

**Standard practice.** State the amplitude and repeat the test at the largest swing used (P-11).

**Strongest reading.** At the amplitude tested, the zero-resistance region is not visibly changed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4b; p. 7
- **Would settle it:** R_xx versus n_e in the gated-current configuration at each square-wave amplitude used for Figs. 2 and 4.
- **Summary:** Shown for one unstated amplitude and one D; the main text later invokes modulation heating to explain bistability.

### A-04: Number of devices

**Check.** The Methods describe 3L, 4L, 5L, 6L-1, 6L-2, 13L-1, 13L-2 and 15L, and Table I lists the same eight (P-8). The count of seven is wrong; no result depends on it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 11; Table I
- **Would settle it:** Correct the count.
- **Summary:** The Methods describe, and Table I lists, eight devices.

### A-05: Density of the 6L fit in Fig. E2a

**Claim (verbatim).** "Data in panel a is taken at ne = 2.44 1012 cm−2 , D = 0.76 V nm−1 with a reference point of ne = −0.058 1012 cm−2" (Fig. E2 caption)

**Internal evidence.** Fig. E2a gives m ≈ 11 µB/carrier. Fig. 1c shows the 6L peak M ≈ 16×10^12 µB cm^-2 near n_e = 1.5×10^12 cm^-2 at D = 0.8 V/nm, and the 6L density axes of Fig. 1a,c end near 2.2×10^12. At 2.44×10^12, m = 11 would need M = 27×10^12, above the peak. At 1.44×10^12, M = 16×10^12, which matches.

**Literature.** None needed.

**Alternatives.** A misprint for 1.44×10^12 is the simplest explanation; the fit itself is not in question.

**Standard practice.** P-8.

**Strongest reading.** The fit gives m ≈ 11 µB/carrier at some ring-of-fire density, not the one printed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a,c; Fig. E2a
- **Would settle it:** The gate voltages of the Fig. E2a image.
- **Summary:** At 2.44e12 Fig. 1a,c put 6L past the magnetization peak, where m near 11 µB per carrier is not possible.

### A-06: Preparation of the Fig. 3f state

**Claim (verbatim).** "In (f) the opposite valley is achieved by modulating the gates to the ‘initialization value’ of (ne , D) = (0.35×1012 cm−2 , 0.98V/nm)" (Methods, p. 13)

**Internal evidence.** The text (p. 5) and caption make Fig. 3e the rising-density (blue) state and Fig. 3f the falling-density (red) state. The Methods prepare 3f from a low density, 0.35×10^12 cm^-2, and at D = 0.98 V/nm, while the 13L maps of Fig. 1b span D ≈ 0.6-0.93 V/nm.

**Literature.** None needed.

**Alternatives.** The Methods may have swapped panels e and f or copied a 4L value.

**Standard practice.** P-8.

**Strongest reading.** Two initializations give oppositely magnetized states (Fig. 3e,f), whatever the exact values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 3 caption; p. 13
- **Would settle it:** A corrected preparation protocol for Fig. 3e,f.
- **Summary:** Disagrees with the text and caption, which make Fig. 3f the falling-density branch, and D = 0.98 V/nm is outside the 13L map.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
