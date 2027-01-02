# Group E

### E-01: LLD accurately captures the excitations

**Claim (verbatim).** "Semi-classical spin-dynamics simulations accurately capture magnetic excitations in the ordered and paramagnetic states" (Abstract)

**Internal evidence.** Ordered state: in Fig. 1g,h the low-energy ridge turns over near |K| ≈ 0.12 at about 0.7 meV and fades, while the data (Fig. 1c–f, Fig. 4a,b) rise to about 1.5 meV by |K| = 0.2–0.25; the upper feature sits near 1.4 meV against 1.8. Fig. 2b lacks the L modulation of 2a. At 30 K, Fig. 3c,d reproduce the central column and main maxima, with more contrast and narrower L width (Fig. 2d against 2c). The simulated TN is about 12 K against 19 K (Fig. A1). The text itself says "reasonably good job".

**Literature.** Classical spin simulations usually need temperature or moment rescaling to compare with quantum S = 5/2 (my judgement, not checked against a source here).

**Alternatives.** Causes of the mismatch could be S normalization, temperature, colour-scale or energy broadening choices, or the couplings; the paper states none of these settings.

**Standard practice.** P-7: departs. P-14: no line cuts or quantitative comparison.

**Strongest reading.** The simulations reproduce qualitative features: a low-energy mode, weak weight above it, short-wavelength broadening, and the 30 K L and Q maxima.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1c–h, 2, 3, 4, A1
- **Would settle it:** Overlay of fitted peak energies from simulated and measured cuts, with stated spin length, broadening and temperature convention.
- **Summary:** Qualitative agreement only; ordered-state dispersion and TN differ markedly.

### E-02: Simulated TN comparable with measurement

**Claim (verbatim).** "The calculated order parameter, shown in Appendix A is comparable with the measured TN." (Sec. IV.C)

**Internal evidence.** Fig. A1: the simulated order parameter collapses near 12 ± 1 K; the measured intensity near 19 ± 1 K. Ratio about 0.63.

**Literature.** None.

**Alternatives.** A classical S² versus quantum S(S+1) scale factor (1.4 for S = 5/2) would move 12 K to about 17 K (my estimate, mean-field reasoning); the paper applies and discusses no such correction. The small Jc = 0.002 meV may also lower it.

**Standard practice.** P-14: departs.

**Strongest reading.** The model orders at a temperature of the same order, about one third low.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. A1
- **Would settle it:** State the discrepancy and any rescaling; test Jc.
- **Summary:** 12 K against 19 K.

### E-03: LLD captures the optical branch and requires J′ = 0.75

**Claim (verbatim).** "They capture the development of a ferrimagnetic optical branch where the optical gap requires a strong defect-driven exchange of J′ = 0.75 meV." (Sec. IV.C)

**Internal evidence.** Fig. 1g,h show only weak, broad weight near 1.4 meV at zero Q; the data centre is near 1.8 meV. Only one J′ is shown, so "requires" is not demonstrated by LLD; J′ comes from the LSWT fit.

**Literature.** None.

**Alternatives.** Weight from finite-cluster or disorder states.

**Standard practice.** P-14: no scan of J′.

**Strongest reading.** LLD with J′ = 0.75 meV gives some weight above the acoustic band, somewhat below the measured mode.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g,h
- **Would settle it:** LLD for several J′ values with extracted upper-mode energies.
- **Summary:** Only a weak upper feature, below the data; no J′ dependence shown.

### E-04: LLD shows a larger stiffness than MBT

**Claim (verbatim).** "We also find that J′ generates a larger effective spin stiffness when compared to MBT, in agreement with the effective LSWT calculations." (Sec. IV.C)

**Internal evidence.** No MBT simulation, simulated stiffness, slope or J′ scan is shown. By eye, the simulated ridge in Fig. 1g,h reaches about 0.7 meV at |K| ≈ 0.12, above MBT's rise over its gap there (about 0.4–0.5 meV, Fig. 1i, C-005), so it is consistent with a stiffer branch. It then turns over and does not follow the MST data, and its low-q part is hidden by colour saturation.

**Literature.** C-005 for the MBT dispersion.

**Alternatives.** An unshown analysis of the simulation output may exist.

**Standard practice.** P-14: departs.

**Strongest reading.** The simulated branch appears to rise faster than MBT's near the zone centre; the size of the effect and its origin in J′ rest on the spin-wave model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g–j; Sec. IV.C; C-005
- **Would settle it:** Dispersion extracted from LLD for MST and MBT parameters, with fitted slopes.
- **Summary:** The figures are consistent with a stiffer simulated branch, but no stiffness is extracted and J′ is not varied.

### E-05: Good agreement along (0,0,L) at 2 K

**Claim (verbatim).** "LLD calculations of broad and modulated interlayer (0, 0, L) dispersion shown in Fig. 2(b) show good agreement with the observed data shown in Fig. 2(a)." (Sec. IV.C)

**Internal evidence.** Fig. 2a has low-energy maxima near L ≈ 5 and 7.5 and a dip between; Fig. 2b is nearly flat in L below 0.5 meV and has a weak band near 1.3–1.5 meV that 2a does not show.

**Literature.** None.

**Alternatives.** Colour saturation may hide modulation in 2b.

**Standard practice.** P-14: departs.

**Strongest reading.** Both show broad low-energy weight across L.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** L cuts at fixed energies, data and simulation overlaid.
- **Summary:** Only the broad low-energy weight agrees; modulation and the upper band do not.

### E-06: 30 K correlations peak at L = 5.5

**Check.** Fig. 2d peaks near L ≈ 5–5.5 as 2c does; the simulated width in L is visibly narrower, which the claim does not address.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Peak position agrees.

### E-07: LLD supports dimer-like states

**Claim (verbatim).** "the LLD calculations support the existence of dimer-like defect-bound states between MnSb and MnMn spins above TN." (Sec. IV.C)

**Internal evidence.** Fig. 3d reproduces the bond pattern. Only the second-neighbour J′ is in the model, so the pattern follows from the input.

**Literature.** None.

**Alternatives.** Same pair correlation without bound states (C-03).

**Standard practice.** P-5: consistency check, not independent evidence.

**Strongest reading.** The model with J′ on that bond is consistent with the measured map.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d; Eq. 1
- **Would settle it:** Simulations including competing bonds, compared quantitatively.
- **Summary:** A consistency check of the assumed bond, not evidence of bound states.

### E-08: Simulation parameters

**Claim (verbatim).** "We used J0 = −0.075 meV, J′ = 10×J0, Jc = 0.002 meV, and D = −0.002 meV for LLD simulations." (Sec. IV.C)

**Internal evidence.** 10 × J0 = −0.75 meV, ferromagnetic in the paper’s convention (J′ > 0 AFM). The figures show ferrimagnetic behaviour and the text quotes 0.75 meV, so this is a sign slip in the text. D = −0.002 meV differs from D = 0 in Sec. IV.A–B, without consequence at this size.

**Literature.** None.

**Alternatives.** The code could have used the wrong sign; the 30 K maxima at L = 5.5 rule that out.

**Standard practice.** P-9: departs.

**Strongest reading.** J′ = +0.75 meV was presumably used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. IV.A, IV.C
- **Would settle it:** Write J′ = −10 J0 and list spin length and broadening.
- **Summary:** The stated J′ has the wrong sign.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
