# Group D: Interpretation of the temperature dependence

### D-01: quenching is thermal depopulation of weakly localised donors

**Claim (verbatim).** "The monotonic quenching of the shallow-donor and Hi EPR signals, which become negligible at ~50 K, is consistent with thermal depopulation of weakly localized donor states, in agreement with previous spectroscopic studies of H-related shallow donors in ZnO [9,14]." (Sec. 3, p. 7)

**Internal evidence.** The fitted component amplitudes fall to zero by 40-50 K (C-02). The air H_i values are 0.45, then 0.55 at 15 and 20 K, so "monotonic" holds within the reading uncertainty (± 0.15). Disappearance of an EPR line on warming has more than one cause: ionisation to the conduction band, exchange or hopping with other donors, and spin-lattice relaxation broadening, which the saturation and linewidth data needed to separate are not shown (C-01). [5] estimated a 2.7 meV ionisation energy from the conductivity of the H2 sample, which is of the right size for loss by 50 K (C-001).

**Literature.** Ref. [14] (abstract only, C-004) reports muonium paramagnetic centers forming "below about 40 K" in ZnO, a temperature scale that matches. Ref. [9] (abstract only, C-002) identifies a shallow H donor by ENDOR; its abstract gives no temperature behaviour, so the stated agreement could not be checked for it.

**Alternatives.** Relaxation broadening of a still-populated donor out of the fit; line merging with the strong V_O+ or Zn_i components at higher T. Nothing excludes them.

**Standard practice.** Ionisation of a donor is shown by the signal and a measured thermal activation fitted to the intensity (P-8, P-24). No activation energy is derived here.

**Strongest reading.** The fitted shallow-donor and H_i amplitudes vanish by 40-50 K, a temperature scale compatible with weakly bound hydrogen-like donors (C-004); the mechanism is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 9; C-004; C-002
- **Would settle it:** the power dependence of the two signals at 5-40 K and their linewidths, and an Arrhenius fit of the amplitude.
- **Summary:** The 40-50 K scale matches [14], but loss by relaxation broadening is not excluded and [9]'s abstract does not cover the temperature behaviour.

### D-02: charge redistribution involving deep oxygen-vacancy states

**Claim (verbatim).** "consistent with charge redistribution among donor-related defects involving deep oxygen-vacancy states" (Abstract; mechanism on p. 8 and in the Conclusions)

**Internal evidence.** The mechanism (p. 8): "electrons released by thermal ionization of shallower donor centers are captured by initially EPR-silent VO2+ centers, increasing the population of paramagnetic VO+". The check of the paper's own numbers. In the paper's normalisation DI_corr = DI T x (Q ratio) is proportional to the number of spins for Curie-law S = 1/2 centers, so the components can be added. N2 (Fig. 4a, 5 to 50 K, ± 0.15 each): shallow donor 0.5 to 0 (loss 0.5), Zn_i 0.3 to 1.1 (gain 0.8), V_O+ 1.4 to 5.15 (gain 3.75); the total of the three goes from 2.2 to 6.25 (x2.8). Air (5 to 50 K): H_i 1.2 to 0 (loss 1.2), Zn_i 2.1 to 2.2 (gain 0.1), V_O+ 1.15 to 8.2 (gain 7.05); the total goes from 4.45 to 10.4 (x2.3). The V_O+ gain exceeds the loss of the donors the model says supply the electrons by a factor of about 7.5 (N2; 3.75/0.5, range 5 to 11 for ± 0.15 readings) and 6 (air; 7.05/1.2), and the total of the EPR-visible centers grows by 2-3 times. A closed transfer among the visible centers cannot do this; it needs an EPR-silent reservoir that the paper does not identify or measure, or a different cause for the rise (C-01, C-04). If Zn_i is also counted as a source, a window can be found in the air sample (15 to 60 K: Zn_i loss 3.1 plus H_i loss 0.45 against a V_O+ gain of 5.4, with the total still up 28%) but not in the N2 sample, where Zn_i rises over the same range.

**Literature.** [5] describes V_O+ as a compensating center in impurity-band conduction and lists the same states (C-001). [13] (not read, C-006) is cited for the V_O levels; the argument needs a thermal ionisation of the shallow donors and a capture by V_O2+, which a deep level (530 meV) can provide. No outside source tests the transfer.

**Alternatives.** Saturation relief and the correction (C-01); an EPR-silent source of the electrons; a change of the V_O+ line's lineshape with T so that the fitted amplitude changes without population change; the possibility that part of the fitted "V_O+" is a different line (B-04). None is excluded by a measurement (P-8, P-13).

**Standard practice.** A transfer between centers is shown by a conserved total, or by an accounted-for reservoir, plus a second measurement (for example Hall or photo-EPR) that tracks the carriers (P-8, P-13).

**Strongest reading.** On warming from 5 to about 50 K, the fitted V_O+ intensity grows as the fitted shallow-donor or H_i intensity falls. That is qualitatively what a transfer would do, but in the paper's own units the gain is several times the loss, so the data do not support a transfer among the observed centers, and the mechanism is a hypothesis. The paper's wording is "consistent with" and its sink is EPR-silent V_O2+ (p. 8), so an unmeasured EPR-silent electron reservoir is not excluded; that is why the verdict is Partially Supported, not Unsupported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01, C-04
- **Basis:** paper: Fig. 4, p. 9 (values read at 300 dpi); C-001
- **Would settle it:** a power-independent intensity series with absolute spin numbers (a spin standard) and a Hall or photo-EPR measurement on the same powder, to account for the electrons.
- **Summary:** The V_O+ gain between 5 and 50 K is about 6-7 times the loss of H_i or the shallow donor, and the visible total grows 2-3 times; a transfer among the observed centers does not balance.

### D-03: the atmosphere redistributes the population among donor states

**Claim (verbatim).** "Thus, the annealing atmosphere does not simply change the concentration of paramagnetic defects in ZnO microparticles but redistributes the population among donor states with different degrees of electron localization." (Sec. 3, p. 9)

**Internal evidence.** The atmosphere comparison rests on one spectrum set per atmosphere, in arbitrary units that cannot be compared between samples (the Fig. 1 caption says so; no mass, spin standard or filling factor, A-02). "Redistributes" means a fixed total moves between states; this would need the same total number of donors in the two samples and the shift of weight between them. Fig. 4 gives DI_corr at 5 K: N2 total 2.2, air total 4.45 (± 0.3), in separate units, so the totals cannot be compared. The temperature-driven change within one sample (D-02) is a different effect from the difference between atmospheres, which the sentence merges. The authors' best reply is that "redistributes" only means different relative weights, which Fig. 4 at 5 K shows (N2: 23, 14, 64% for shallow donor, Zn_i, V_O+; air: 27, 47, 26% for H_i, Zn_i, V_O+) and that the Fig. 1 factors (x19, x17.6) suggest similar totals. That weaker statement is supported, as far as the fits are (B-03), but the sentence says the atmosphere does "not simply change the concentration", and the same Fig. 4 totals differ by a factor 2 (2.2, 4.45) while the Fig. 1 caption forbids a quantitative comparison.

**Literature.** None cited.

**Alternatives.** The two atmospheres change both the number and the kind of centers; the data cannot separate these.

**Standard practice.** A statement that the total is conserved needs absolute spin concentrations for each sample (P-6, P-8).

**Strongest reading.** The N2 and air samples have different relative weights of the fitted components (B-03). Whether they differ in total number of centers, or by a shift between states, is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-03, B-05, D-02
- **Basis:** paper: Fig. 1 caption, p. 5; Fig. 4, p. 9
- **Would settle it:** absolute spin concentrations (against a spin standard, with mass) of each fitted component in each sample.
- **Summary:** No absolute or conserved total is shown, so "redistribution" cannot be told from a change in concentration; the sentence also mixes the temperature effect with the atmosphere effect.

### D-04: photoluminescence supports the deep nature of V_O [13]

**Check.** Ref. [13] could not be opened (metadata only, C-006). The numbers (green band near 2.45 eV, a V_O donor level about 530 meV below the conduction band, a metastable V_O2+ level near 140 meV) were not checked. Nothing in the paper under review depends on them except the "deep donor" wording; the argument only needs the V_O levels to be deep, which [5] and the general literature on V_O (not opened here) also state.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the text of [13].
- **Summary:** [13] could not be read; the PL numbers are unchecked.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02 (D-03, F-01)
- Registry changes made in this phase: none
