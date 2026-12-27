# Group C: Bilayers

### C-01: two time constants in bilayers

**Claim (verbatim).** "the IMPLS response of the perovskite on SnO2 and the perovskite with spiro shows two distinct time constants" (p.3)

**Internal evidence.** Fig. 3a shows two maxima at low intensity; 3b,c show a peak and an upturn at high frequency at all intensities.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-6.

**Strongest reading.** Two features are visible in the imaginary parts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Summary:** Two features are visible in the imaginary parts.

### C-02: transfer function for a bilayer

**Claim (verbatim).** "we derive a transfer function of the shape" (p.4, eq. (7))

**Internal evidence.** The Jacobian of S6-S7 and the variation of np reproduce S22-S25 and S31-S34.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-8.

**Strongest reading.** Re-derivation of S6-S36 gives the same poles and zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S6
- **Summary:** Re-derivation of S6-S36 gives the same poles and zero.

### C-03: single peak can mislead

**Claim (verbatim).** "A single peak in the imaginary part (or in equivalent time-domain methods, a monoexponential decay), therefore, does not guarantee that the result reflects the recombination lifetime." (p.4)

**Internal evidence.** When w0 nears a pole, eq. (7) reduces to the shape of eq. (1) with a frequency that need not be a recombination rate. In the SnO2 stack the features merge at high intensity. Related cautions for transients are in [C-003].

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-7.

**Strongest reading.** Pole-zero cancellation follows from eq. (7) and Fig. 3a shows the merging.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: eq. (7), Fig. 3a; C-003
- **Summary:** Pole-zero cancellation follows from eq. (7) and Fig. 3a shows the merging.

### C-04: kinetic model adequate

**Claim (verbatim).** "The kinetic model reproduces both, and we therefore consider it an adequate description of the interplay between charge transfer and recombination." (p.4)

**Internal evidence.** Fig. 3d-f: time constants follow the model, with spiro tau_c2 off by up to about 40 %. Fig. S9: below 0.1 sun measured PL falls under the model (about threefold at 0.01 suns, SnO2), and nid is 1.3 against 1.5 for spiro. The fit used PL only above 0.1 sun (S8). Narrower statement: adequate from 0.1 to 2.5 suns.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-6.

**Strongest reading.** Good over the fitted range; below it the predicted PL departs by up to about threefold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9; S8
- **Would settle it:** Fit including the low-intensity PL, or state the range.
- **Summary:** Good over the fitted range; below it the predicted PL departs by up to about threefold.

### C-05: kint and transfer time constrained

**Claim (verbatim).** "SI section S9 demonstrates that kint and τtr are well constrained." (p.4)

**Internal evidence.** S10 and S12 show sharp minima for both. S11: tau_tr is constrained to about a factor of two, but the cost for kint rises only about 35-55 % across 2e-10 to 2e-9 cm3/s, a tenfold range. Profiles give relative cost with no noise-based confidence level. Reviewer calculation (05_methods, Topic 4): doubling or halving this kint changes the control limit from 202 to 126 or 323 ns, and the whole plotted range, 2e-10 to 2e-9, gives about 420 to 90 ns. Narrower statement: constrained for the SnO2 and OAI/spiro stacks.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-12.

**Strongest reading.** kint of the untreated spiro stack is weakly constrained, and it controls the control-device limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. S10-S12
- **Would settle it:** Confidence intervals from the measurement noise; a temperature series.
- **Summary:** kint of the untreated spiro stack is weakly constrained, and it controls the control-device limit.

### C-06: bulk rates undetermined

**Claim (verbatim).** "As the bulk recombination rates are not dominant, τbulk and kbulk remain mostly undetermined by our fits." (p.4)

**Internal evidence.** tau_bulk is flat in all three and kbulk flat in S11 and S12, but S10 shows a minimum near 1.2e-10 cm3/s with cost rising about 200 % at 3e-10. The value is not in Table 1. Narrower statement: undetermined for the spiro stacks.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-12.

**Strongest reading.** kbulk has a clear minimum for the SnO2 stack.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10
- **Would settle it:** Report the fitted SnO2 kbulk.
- **Summary:** kbulk has a clear minimum for the SnO2 stack.

### C-07: energy offset needs temperature data

**Claim (verbatim).** "Without these, ∆E can be significantly increased without the fit getting much worse" (p.4)

**Internal evidence.** S11 and S12 show plateaus above the optimum (about 8 % and 35 %). S10 shows the cost rising about 100 % by 0.22 eV. Narrower statement: applies to the two spiro stacks.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-12.

**Strongest reading.** True for the spiro stacks, not for the SnO2 stack.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S10-S12
- **Would settle it:** Temperature-dependent IMPLS.
- **Summary:** True for the spiro stacks, not for the SnO2 stack.

### C-08: second-order interface recombination needed

**Claim (verbatim).** "Treating it as a first-order process (Rint ∝ p) instead makes ω0 much less dependent on light intensity, and the model fails to reproduce the data" (p.4)

**Internal evidence.** The misfit is large for both spiro stacks and smaller but systematic for SnO2. It excludes first-order recombination within this 0D model; trapped-carrier models were not tried, as the paper says.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** Checklist P-5.

**Strongest reading.** Fig. S13 shows clear misfits within this model family.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S13
- **Summary:** Fig. S13 shows clear misfits within this model family.

### C-09: transfer times

**Claim (verbatim).** "We extract a charge-transfer time of 310 ns compared with only 10 ns for the FAPbI3 /spiro bilayers." (p.4)

**Internal evidence.** The spiro fast pole is near 1e8 (tau_c2 about 9-13 ns) while data end near 6e7 (Fig. 3b): it is inferred from the rising flank. The paper says the peak exceeds the frequency limit. No uncertainty is given; S11 suggests about a factor of two. Narrower statement: 310 ns, and a spiro transfer time of order 10 ns.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-2, P-10.

**Strongest reading.** 310 ns lies in the measured band; 10 ns corresponds to a pole above the highest data point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Table 1
- **Would settle it:** Spectra extending beyond 30 MHz, or time-resolved data.
- **Summary:** 310 ns lies in the measured band; 10 ns corresponds to a pole above the highest data point.

### C-10: transfer limited by diffusion

**Claim (verbatim).** "The charge transfer to the spiro can therefore be considered efficient and is limited primarily by the hole diffusivity in the perovskite." (p.5)

**Internal evidence.** 4 d^2/(pi^2 D) = 5.6 ns for D = 0.26 cm2/s; 1.9 ns at three times that mobility and 17 ns at a third. No mobility is measured. Narrower statement: consistent with diffusion limitation if the mobility is about 10 cm2/Vs.

**Literature.** Cited: [48]. Sources opened are in the citations table.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-5.

**Strongest reading.** The 6 ns diffusion time rests on an assumed mobility of 10 cm2/Vs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; S11
- **Would settle it:** An independent mobility or a thickness series.
- **Summary:** The 6 ns diffusion time rests on an assumed mobility of 10 cm2/Vs.

### C-11: OAI lowers interface coefficient

**Claim (verbatim).** "Upon OAI treatment, the interfacial recombination coefficient of the spiro interface is reduced by almost an order of magnitude" (p.5)

**Internal evidence.** 6e-10/8e-11 = 7.5. Reviewer calculation: alpha*kint*exp(dE/kT), the loss coefficient per absorber n*p before the electrostatic term, is 3.2e-7 (control) and 4.3e-7 cm3/s (OAI). The paper states the offset 'partly counteracts' and gives a twofold PL ratio. Narrower statement: the fitted kint is lower; the net interface loss changes much less.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-12.

**Strongest reading.** The fitted kint falls 7.5 times, offset by a larger fitted energy offset, which the paper notes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; p.5
- **Would settle it:** An independent measurement of dE (photoemission) and a refit.
- **Summary:** The fitted kint falls 7.5 times, offset by a larger fitted energy offset, which the paper notes.

### C-12: electrostatic term above one sun

**Claim (verbatim).** "For the SnO2 /FAPbI3 bilayer at light intensities above 1 sun, the electrostatic term in eq. (6) becomes important" (p.5)

**Internal evidence.** Fig. S14: tau_0 falls below the model from about 0.1-0.2 suns and tau_c2 from about 0.3; both data sets end near 0.8 suns, so they cannot show an onset above 1 sun. Only tau_c1 extends to 2.5 suns. The mechanism is unaffected; the stated threshold is wrong.

**Literature.** No outside source needed.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-8.

**Strongest reading.** Without the term the fit already departs from the data well below one sun.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S14; Fig. 3d
- **Would settle it:** Correct the threshold to about 0.1-0.3 suns.
- **Summary:** Without the term the fit already departs from the data well below one sun.

### C-13: agreement with literature transfer rates

**Claim (verbatim).** "lies in the range of previously reported values of ktr = 5 × 106 /s to 8 × 108 /s" (p.4)

**Internal evidence.** [50] reports extraction rates of order 1e7 /s for MAPbI3/spiro [C-004], near the lower end. [40] and [51] were not read.

**Literature.** Cited: [40], [50], [51]. Sources opened are in the citations table.

**Alternatives.** Ordinary explanations are covered under Internal evidence; the narrower reading there is what survives them.

**Standard practice.** Checklist P-7.

**Strongest reading.** Only [50] could be read; the upper end of the range was not checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** Reading [40] and [51].
- **Summary:** Only [50] could be read; the upper end of the range was not checked.

## Group C summary

- Verdicts: 4 Supported, 7 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05
- Registry changes made in this phase: none
