# Group D: comparison, mechanism and model

### D-01: Fit parameters agree with Tc fit

**Claim (verbatim).** "The fit … yields the parameters of … interface suppression γB = 1, resistivity ρF = 3.75 ρS , ρN = 0.16 ρS , and coherence length ξF = 1.9 ξS , ξN = 15 ξS of the N and F layers, in good agreement with the parameters extracted from fitting the dependence of the critical temperature" (p. 5)

**Internal evidence.** Fig. S4 uses H = 35 Tc and ξF = 1.9 ξ, but γB = 0.5 (not 1) and ρF = 4.2 ρ; it has no N layer, so ρN and ξN are untested. The S4 curve also lies well above the two points near 7 nm.

**Alternatives.** Shared values may have been carried from one fit to the other.

**Standard practice.** State which parameters were fixed (P-21).

**Strongest reading.** The F-layer parameters of the two fits are similar, apart from a factor of two in γB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 6a, S4
- **Would settle it:** a table of free and fixed parameters with uncertainties.
- **Summary:** γB differs twofold and N parameters are unchecked.

### D-02: Niobium shows no memory

**Check.** The Nb trace in Fig. 7a is flat at zero on the plotted scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Flat control trace.

### D-03: Effect originates in the magnetic subsystem

**Check.** "This confirms that the observed effects originate from the magnetic subsystem of the structure": removing the Co (and Al) removes the effect (Fig. 7a). The Nb film also differs in thickness, but a magnetic origin is strongly favoured by the 2.5 mT scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No history dependence without ferromagnet.

### D-10: Vortices ruled out

**Claim (verbatim).** "ruling out Abrikosov vortex pinning and flux motion as the primary mechanism." (p. 6)

**Internal evidence.** A film without Co has no domain stray fields, so it tests only vortices caused by the applied in-plane field.

**Literature.** In Nb/Co multilayers, domain stray fields generate Abrikosov vortices that dominate transport [C-001].

**Alternatives.** Stray-field vortices pinned in the remanent state, which would also change LK and Qi and persist at zero field.

**Standard practice.** A test with the ferromagnet present, such as drive-power or field-cooling dependence (P-6).

**Strongest reading.** Vortices from the applied field alone are excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; C-001
- **Would settle it:** compare the remanent state after warming above Tc but keeping the magnetization, then recooling in zero field.
- **Summary:** The control cannot test vortices induced by the ferromagnet.

### D-04: Without Al at most 1-1.5 MHz

**Claim (verbatim).** "SRRs fabricated from the multilayer structure without the top Al layer (blue points in Fig. 7) exhibit a memory effect, with a resonant frequency shift not exceeding approximately 1–1.5 MHz." (p. 6)

**Internal evidence.** The Fig. 7a points the claim names stay under 0.75 MHz. The supplement reports scatter reaching 2.5 MHz in one experiment, and in Fig. S3 an Al-free resonator moves up to about 2.7-3 MHz from its starting value (3.4 MHz span within one trace). The claim is worded about SRRs without Al, not about one run.

**Alternatives.** Fig. 7a may show a quieter run or a different resonator (S3 lies at 4.61-4.62 GHz).

**Standard practice.** Report all runs and resonators (P-15).

**Strongest reading.** One run stays below 1 MHz; others reach 2.5-3.4 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3 and its text
- **Would settle it:** all Al-free runs on one plot with sample identifiers.
- **Summary:** The supplement shows larger shifts than the stated bound.

### D-05: Factor of three agrees with theory

**Claim (verbatim).** "This is reduced by a factor of ∼ 3 compared to analogous structures incorporating an aluminum layer, in full agreement with the predictions of the microscopic model proposed in Ref. [40]." (p. 6)

**Internal evidence.** The ratio is between 1 and 5 in frequency depending on which Al-free number is used (A-04). With the paper's 1-1.5 MHz bound it is 2.4-3.6, and Fig. 7a does show a smaller shift without Al; the bound itself fails against Fig. S3 (D-04).

**Literature.** Ref. [40] could not be read [C-003].

**Alternatives.** Sample variation.

**Standard practice.** Compare like quantities, ΔLK/LK for the same states (P-12).

**Strongest reading.** The Al-free response in Fig. 7a is smaller than the Al-capped one; the factor could be anything from about 1 to 6, and agreement with Ref. [40] could not be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Figs. 7a, S3
- **Would settle it:** as for A-04, plus the model prediction for these layer thicknesses.
- **Summary:** A reduction is seen in Fig. 7a; the factor and the agreement with theory are not established.

### D-06: Al-free response is stochastic

**Claim (verbatim).** "the resonant frequency variation in structures without the aluminum layer is stochastic: the effect is not reproducible from sample to sample and exhibits no symmetry under field reversal." (p. 6)

**Internal evidence.** Fig. S3 shows one resonator, two runs per polarity: irregular, run-dependent and asymmetric. No second Al-free sample is shown.

**Alternatives.** Measurement instability in that run or sample; temperature drift (P-4).

**Standard practice.** At least two or three samples for a sample-to-sample statement (P-15).

**Strongest reading.** In one Al-free resonator the response did not repeat between runs and was not symmetric.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** data from further Al-free resonators.
- **Summary:** Run-to-run irregularity is shown; sample-to-sample is not.

### D-07: With Al reproducible and symmetric

**Claim (verbatim).** "for samples with the metallic coating, the functional dependence ∆fres (B∗ ) is reproducible across different resonators and remains symmetric under a change in the sign of the applied field." (p. 6)

**Internal evidence.** Two resonators (Fig. 7a). Both rise with B* and peak near 31 mT, but the 6.5 GHz one has extra bumps and keeps 4.5 MHz at 80 mT while the 4.7 GHz one returns to zero. Δf/f at the peak is 1.3e-3 against 7.7e-4. Symmetry is shown only for the 4.7 GHz resonator (Fig. 4b).

**Alternatives.** Different domain structure in the two chips.

**Standard practice.** Both polarities for each resonator, overlaid as ΔLK/LK (P-15).

**Strongest reading.** Two resonators share a broad maximum near 30 mT; one is symmetric in polarity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4b, 7a
- **Would settle it:** negative-polarity and higher-field data on the 6.5 GHz resonator.
- **Summary:** The two curves differ substantially above 40 mT.

### D-08: Current flows mainly in Al

**Claim (verbatim).** "the low-resistivity aluminum layer effectively shunts the ferromagnetic structure, such that, when the spin valve is open, the supercurrent flows primarily through the aluminum layer." (p. 6)

**Internal evidence.** No computed current or superfluid-density profile is shown. Al is above its own Tc, so its share depends on the induced pair amplitude, not only on ρN.

**Alternatives.** Current mainly in the thick Nb layer.

**Standard practice.** Show λ(x)^-2 for both states from Eq. S4.

**Strongest reading.** A low resistivity allows a large share if the Al is strongly proximitized.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Suppl. model
- **Would settle it:** the computed λ(x)^-2 profile.
- **Summary:** Asserted without the profile that would show it.

### D-09: Shunt layer enhances and stabilizes

**Claim (verbatim).** "The inclusion of a metallic shunt layer enhances the effect and, importantly, improves its reproducibility by compensating for the intrinsic non-reproducibility of the ferromagnetic domain structure." (Conclusion)

**Internal evidence.** Rests on one Al-free resonator (Figs. 7a, S3) against two Al-capped ones (D-05 to D-07). The Al-capped curves are smoother and larger in Fig. 7a.

**Literature.** Ref. [40] not readable [C-003].

**Alternatives.** Chip-to-chip or run-to-run differences unrelated to Al; the Al also protects the top Nb from oxidation, which changes the active stack.

**Standard practice.** Several resonators of each stack from one run (P-15).

**Strongest reading.** In the few devices measured, the Al-capped ones gave smoother and larger responses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05, D-06, D-07
- **Basis:** paper: Figs. 7a, S3
- **Would settle it:** a matched set of several resonators per stack.
- **Summary:** An association in very few devices; the causal mechanism is not tested.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: D-03 split into D-03 and D-10; D-03 and D-07 parts marked non-headline
