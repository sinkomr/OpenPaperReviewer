# Phase 3: Group C, Gaps in the ab plane

### C-01: ab gap parameters

**Claim (verbatim).** "Δ1 = 0.6 𝑚𝑒𝑉 , 𝑘1 = 0.388; Δ2 = 1.66 𝑚𝑒𝑉 , 𝑘2 = 0.404; Δ3 = 3.1 𝑚𝑒𝑉 , 𝑘3 = 0.208" (Fig. 4 caption; Table 1)

**Internal evidence.** A BTK sum with these values at 4.2 K gives R(0)/R0N = 0.607 with SF = 1.02 against 0.601 read from Fig. 6a (recomputed here). Fig. 5 shows a close match below 4.5 meV. Seven free parameters are used, thermal width 3.5 kT is 1.3 meV, and no error bars, correlation or alternative minima are given. 2Δ3/kTc = 10 against 3.5 for weak coupling.

**Literature.** Full-text tunneling works give gap edges of 1.26 meV and 0-0.3 meV [C-004] and about 1.3 and 0.7 mV [C-005]; these are c-axis tunneling data, so they are not a direct test of ab-plane values; the paper quotes at most 1.7 meV (measured) and a simulated shoulder near 3 meV for [25] and makes no explicit comparison for Δ3.

**Alternatives.** Critical-current or spreading-resistance contributions near 3 meV [C-009]; a continuous gap distribution; CDW-related phonons at 3-6 mV, which [C-002] invoked for the c contact.

**Standard practice.** Parameter uncertainties, correlations and several contacts (P-18, P-22, P-17).

**Strongest reading.** A three-component BTK sum with these values describes this contact's curve at low bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; C-004; C-005
- **Would settle it:** Fits for several contacts and temperatures with a chi-square map over Δ, k, Γ, Z.
- **Summary:** These values reproduce the low-bias curve, but no uncertainties or uniqueness test are given and 3.1 meV is far above the tunneling values the paper cites.

### C-02: Two- and three-gap curves coincide in dV/dI

**Check.** Fig. 4 curves 3 and 4 overlap on the plotted scale; the difference appears only in the second derivative (C-03). (P-5)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows the two calculated curves overlapping on its scale.

### C-03: Three gaps fit d2V/dI2 better

**Check.** Fig. 5: the three-gap curve follows the data to about 4.5 meV, the two-gap curve does not below 3 meV. Both depart from the data at 5-8 meV. This compares the two fits shown; it is not evidence that the number of gaps is three (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows the two-gap curve missing the shoulder near 1 meV and the peak at 2 meV, which the three-gap curve follows.

### C-04: Scaling factor selects three gaps

**Claim (verbatim).** "Within the framework of the BTK model, the scaling factor cannot exceed 1. Based on this, the three-slot model should be preferred." (Sec. 4.2, p. 9)

**Internal evidence.** SF compares the measured and model depth after R0N is itself estimated from the fit (p. 9), so it is not an independent check. The same paper keeps a c-direction fit with SF = 1.9 (E-04).

**Literature.** [C-002] states that SF > 1 can arise for strongly broadened curves and that such parameter sets should then be discarded.

**Alternatives.** An error in R0N changes SF for both models.

**Standard practice.** A measured normal-state resistance (P-21).

**Strongest reading.** Given the inferred R0N, the three-gap set is the more self-consistent of the two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 8; C-002
- **Would settle it:** A normal-state dV/dI of the contact.
- **Summary:** A measured Andreev signal cannot exceed the model maximum, but SF depends on a normal resistance inferred by the same fit and the paper accepts 1.9 elsewhere.

### C-05: Three gaps in the ab plane

**Claim (verbatim).** "three gaps were identified in the 𝑎𝑏 plane" (Abstract; Conclusion 2)

**Internal evidence.** The evidence is that a three-term sum fits one 4.2 K curve better than a two-term sum (C-03) and gives SF near 1 (C-04). No field or temperature dependence shows that the three terms behave as gaps, and no uncertainties are given.

**Literature.** No full-text source opened here reports an NbSe2 gap near 3 meV [C-004, C-005], but both are c-axis tunneling studies and do not directly test ab-plane values; the paper quotes only a simulated shoulder near 3 meV from [25], read here as abstract only [C-007], and that abstract argues against a discrete two-gap picture.

**Defence.** Fig. 5 and p. 9 answer part of the objection: two terms miss d²V/dI² below 3 meV and need SF = 1.387 > 1, while three terms follow it to about 4.5 meV with SF near 1. This shows that this curve needs a third term within a common-Z BTK model; it does not show that the term is a distinct gap.

**Alternatives.** Anisotropic continuum of gaps; critical-current or phonon structure at 3 meV [C-009, C-002]; the second derivative showing further structure at 5-9 meV that no gap model includes.

**Standard practice.** Reproduction on several contacts, temperature and field dependence of each term (P-10, P-17, P-23).

**Strongest reading.** At 4.2 K this one ab contact is described better by three BTK terms with a common Z than by two; that narrower statement is established, the identification of three gaps is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; C-004; C-005
- **Would settle it:** Temperature dependence of the three fitted gaps up to Tc on several ab contacts; a true third gap must close at Tc.
- **Summary:** Three terms fit this ab contact better than two, but one seven-parameter fit with inferred normal resistance does not identify three distinct gaps.

### C-06: Excess current and break near 80 mV

**Claim (verbatim).** "The break in curve 1 near 80 mV is caused by the transition of the near-contact region to a non-equilibrium state" (Sec. 4.2, p. 9; Fig. 7)

**Internal evidence.** Fig. 7 shows the break. Curve 1 is derived from the constructed normal-state curve of Fig. 6a, so its value at high bias depends on that construction.

**Literature.** [C-002] gives the model.

**Alternatives.** Heating.

**Standard practice.** Temperature or field dependence (P-23).

**Strongest reading.** A plausible assignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 7; C-002
- **Would settle it:** Temperature and field dependence of the break.
- **Summary:** The break is visible; its cause is inferred by analogy.

### C-07: Temperature correction

**Check.** tanh(1.74·sqrt(Tc/T − 1)) with T = 4.2 K, Tc = 7.2 K gives 0.90, and the three corrected values follow. It assumes all gaps follow the BCS curve with one Tc, which is doubtful for a small induced gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 12
- **Summary:** The BCS interpolation at T/Tc = 0.58 gives 0.90.

### C-08: BTK applicability in ab

**Claim (verbatim).** "for the 𝑎𝑏 direction, when the contact size and coherence length are comparable, the BTK equations remain applicable both in terms of the shape of the calculated curves and in terms of their intensity" (Conclusion 3)

**Internal evidence.** SF near 1 is reproduced here from the parameters. R0N is inferred, not measured, and the diameter is 3.7 rather than 6.3 nm (A-03).

**Literature.** [C-003] discusses BTK fits to contacts of this kind.

**Alternatives.** A compensating error in R0N.

**Standard practice.** Measured R0N (P-21).

**Strongest reading.** BTK can reproduce this contact's low-bias curve self-consistently.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4-6
- **Would settle it:** Measured normal-state resistance.
- **Summary:** Shape and depth are reproduced for one contact using a normal resistance inferred from the same model.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
