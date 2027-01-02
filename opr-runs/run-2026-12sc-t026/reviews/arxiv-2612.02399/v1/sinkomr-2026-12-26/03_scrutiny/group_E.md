# Phase 3: Group E, Relaxation and barriers

### E-01: Curvature expected at longer times

**Claim (verbatim).** "The apparent logarithmic behavior at low temperatures is a consequence of the finite measurement duration; extended observation would be expected to reveal similar nonlinear curvature." (p. 3)

**Internal evidence.** For the ring shown, Table S2 gives μ = −1.01(1) at 1.8 K and −1.00(4) at 1.9 K. At μ = −1 Eq. 6 is exactly m/m1 = 1 − (kBT/Ueff) ln(t/t1), a straight line in ln t at all times. With μ = −1.01, T = 1.8 K, Ueff = 41 K and t/t1 = 10⁶ (about a year): kBT/Ueff = 0.0439, ln(t/t1) = 13.8, so m/m1 = [1 − 1.01 × 0.0439 × 13.8]^(1/1.01) = 0.388^0.990 = 0.392, against 1 − 0.0439 × 13.8 = 0.394 for the straight line. The predicted curvature is negligible.

**Literature.** None.

**Alternatives.** Curvature could appear if μ changed at longer times, which the fit does not predict.

**Standard practice.** P-11.

**Strongest reading.** Higher-temperature curves are non-logarithmic; the fitted law predicts that the 80 nm hybrid curves at 1.8–1.9 K stay logarithmic.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 6; Table S2; Fig. 4a
- **Would settle it:** Drop the sentence, or extend the measurement time.
- **Summary:** With the paper's own μ ≈ −1 the fit law is a straight line in ln t.

### E-02: Glassy exponent and plastic creep

**Claim (verbatim).** "The extracted glassy exponent consistently falls within the range −1 ≤ µ < 0, which is associated with plastic creep dynamics [40, 41]." (p. 5; SM Table S2)

**Internal evidence.** Table S2 values run from −1.01(1) to −0.22; two entries are −1.01(1), just outside the stated bound.

**Literature.** Abulafia et al. model plastic creep of a YBCO vortex lattice with U = U0(1 − sqrt(J/Jc)), that is μ = −1/2 [C-011]. Griessen et al. was not opened.

**Alternatives.** μ = −1 is a barrier linear in current, the Anderson–Kim form (recollection, not checked), so values near −1 need not mean plasticity. The source concerns vortices in a crystal, not phase slips in a ring.

**Standard practice.** P-11.

**Strongest reading.** Negative μ; an association with plastic creep is by analogy to vortex matter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2; C-011
- **Would settle it:** Say which exponent the plastic model predicts for phase slips and test it.
- **Summary:** Source supports μ = −1/2 for vortex dislocations, not the whole range or this system.

### E-03: Ueff larger in hybrids

**Claim (verbatim).** "the effective energy scale Ueff is systematically larger in the hybrid rings across all measured thicknesses." (p. 5, Fig. 4b, Table S1)

**Internal evidence.** Table S1: at every shared temperature the hybrid value is larger. 150 nm 84/56 K at 1.8 K to 39/6 K at 2.6 K; 80 nm 41/13 at 1.8 K to 11/6 at 2.3 K; 50 nm 19(2)/6(3), 13(1)/5(1), 8(2)/6(1) (hybrid/pristine). The runs are in the critical-flux regime, Φec > Φc (p. 3 and p. 5), where each ring starts from its own critical state. The applied flux is printed only for the 80 nm hybrid (40 pWb, Fig. 4a).

**Literature.** The interpolation formula follows the standard creep treatment [45], not opened.

**Alternatives.** Above Φc the starting current does not depend much on the applied flux, so unequal drive is not a likely explanation. The fitted μ differs between hybrid and pristine rings, so Ueff values come from curves of different shape; t0 is unknown.

**Standard practice.** P-10: critical-state start satisfies matched drive; Φec and Φc per ring should still be listed. P-8: one ring per condition.

**Strongest reading.** The fitted Ueff is larger in the hybrid ring of each pair at every shared temperature, clearly so except for 50 nm at 2.0 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 4; p. 3 and p. 5 (critical-flux regime)
- **Summary:** Table S1 shows larger values in every shared case; drive flux values should be listed and the 50 nm difference at 2.0 K is small.

### E-04: Difference at matched stiffness at 1.8 K

**Claim (verbatim).** "At T = 1.8 K, this difference is present in the 50 and 150 nm pairs while both films are superconducting and their stiffnesses agree within the reported uncertainties." (p. 5)

**Internal evidence.** Ueff 19(2) vs 6(3) K (50 nm) and 84(2) vs 56(2) K (150 nm); stiffness at 1.8 K read from Fig. 2: about 0.98 vs 0.92 (50 nm) and 4.55 vs 4.40 nH⁻¹ (150 nm), within error bars.

**Literature.** None.

**Alternatives.** One ring per condition; fitted μ differs within each pair.

**Standard practice.** P-10.

**Strongest reading.** The fitted values and stiffnesses are as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 2
- **Summary:** Numbers agree with the tables and figure.

### E-05: Consistent with thermally activated phase slips

**Claim (verbatim).** "The relaxation behavior in both pristine and hybrid samples is consistent with thermally activated phase slips in the electronically inhomogeneous network." (p. 5)

**Internal evidence.** The creep form fits the curves of the ring shown; fits for the other five rings are not shown.

**Literature.** The formula is borrowed from vortex creep [45].

**Alternatives.** Vortex motion within the annulus is the same process in another description; temperature drift is not discussed.

**Standard practice.** Showing representative fits for other rings would help.

**Strongest reading.** Relaxation is compatible with thermally activated dynamics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** A modest consistency claim the fits allow.

### E-06: Increased barriers to collective phase slips

**Claim (verbatim).** "increased barriers to collective phase slips" (Abstract)

**Internal evidence.** The evidence is Ueff, a fitted effective scale defined at the first reading time t1 (Eq. S18), Ueff = Uc + μkBT ln(t1/t0). A larger Ueff at equal T means a slower initial relative relaxation from the critical state, the usual reading of a larger activation barrier. 'Collective' is the name of the creep framework, which the paper calls phenomenological (p. 5; SM p. 6); no measurement gives the size of a phase-slip event.

**Literature.** Creep formalism borrowed from vortex matter [45], not opened.

**Alternatives.** At equal temperature the hybrid ring is farther below its Tc, so the larger barrier is not separate from the Tc shift; it remains for the 50 and 150 nm pairs at 1.8 K, where stiffnesses agree (E-04).

**Standard practice.** P-10.

**Strongest reading.** Within the creep description the paper uses, hybrid rings have larger activation scales. 'Collective' is a label of that description, not a measured property.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; Eq. S18
- **Summary:** Follows from the larger Ueff within a phenomenological creep description; collectiveness itself is not measured.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
