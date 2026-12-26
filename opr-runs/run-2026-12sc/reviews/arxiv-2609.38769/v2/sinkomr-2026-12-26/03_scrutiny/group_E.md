# Phase 3: Group E, Optical efficiency

### E-01: Median optical efficiency

**Claim (verbatim).** "The measured photon-noise scaling implies a median optical efficiency of approximately 0.67" (Abstract)

**Internal evidence.** Solving eta = 2 h nu P (1.17)/(NEP^2 - K^2) on medians read from Fig. 5 gives 0.64-0.72 from 45 fW to 1.9 pW. The result depends on inputs the paper does not state (nu, eta_pb) and on P_inc (C-05). Changing eta_pb from 0.4 to 0.8 with 2*Delta/(h nu) = 0.12 moves eta by roughly +12/-2% about the factor 1.17 used here. It is an efficiency averaged over the test passband, which extends beyond the LW science band. Eq. 10 prints + K where K^2 is needed.

**Literature.** The method follows [C-001] and [C-002].

**Alternatives.** Error in P_inc from mode count or thermometry would move eta in proportion.

**Standard practice.** Give an error budget (P-2, P-9).

**Strongest reading.** As written, for this power model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Sec. IV B
- **Summary:** Reproduced as 0.64-0.72 from the medians, for the stated power model; no uncertainty is given.

### E-02: Additional losses, perhaps waveguide

**Claim (verbatim).** "indicating additional unknown loss sources between the detectors and blackbody radiator, tentatively attributed to losses in the waveguide." (Abstract; Sec. IV B)

**Internal evidence.** 0.67/0.90 = 0.74 is left unexplained, if the 90% absorption and the computed P_inc are right. The paper hedges the waveguide explanation ('might', 'tentatively').

**Literature.** The up-to-30% figure is from a thesis that could not be opened [C-012].

**Alternatives.** Power-model error (mode count, thermometry, filter transmission); absorber efficiency below simulation; backshort or gap tolerances. None is tested.

**Standard practice.** A waveguide or horn variation, or beam and passband measurements (P-3).

**Strongest reading.** Measured efficiency is below the simulated absorption; the cause is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B
- **Would settle it:** Measure devices with smooth or different waveguides; measure the passband.
- **Summary:** A shortfall from 0.9 is indicated under the power model; its location is not tested.

### E-03: Improvement over predecessor

**Claim (verbatim).** "the ∼ 70% efficiency metric is a marked improvement over the ∼ 40% efficiency found for predecessor prototype in J23." (Sec. IV B, p. 6)

**Internal evidence.** This paper gives no detail of how the 40% was obtained.

**Literature.** J23 could not be opened [C-007].

**Alternatives.** A different power model or passband in J23 could account for part of the difference.

**Standard practice.** Compare under one convention (P-9).

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV B
- **Would settle it:** J23's power calculation and efficiency definition, side by side with this one.
- **Summary:** J23's value and power convention could not be checked.

### E-04: Expected absorber efficiency

**Check.** The figure is stated as about 90% in both linear polarizations in [C-006], which cites [4] for it; [4] itself could not be opened [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** A related paper by the group states about 90% in both polarizations, citing [4].

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
