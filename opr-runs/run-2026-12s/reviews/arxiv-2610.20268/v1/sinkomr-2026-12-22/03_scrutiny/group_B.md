# Phase 3: Group B, Sample B (30 nm Nb)

### B-01: Low-temperature reduction

**Claim (verbatim).** "at T = 10 mK, Ic RN = 1.1 mV for the 10-µm square junction, approximately 30% below the reference SIsS value of 1.6 mV." (Sec. III)

**Internal evidence.** 1.1/1.6 = 0.69. jc·RN·A gives 1.08 mV (B) and 1.60 mV (reference).

**Literature.** [34] reports about 20 % reduction for the same stack [C-001].

**Alternatives.** The statement compares two named values and makes no cause claim; cause is B-02.

**Standard practice.** No uncertainty or junction count. (Checklist: P-2.)

**Strongest reading.** The two junctions differ by about 30 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2b
- **Summary:** The quoted values reproduce from Table I.

### B-02: Reduction caused by the ferromagnet

**Claim (verbatim).** "the ferromagnetic layer already reduces Ic RN" (Sec. III)

**Internal evidence.** The comparison is to a junction with 3.6 times lower RN·A and 8 times smaller area (A-01). No field or magnetization state is given.

**Literature.** [34] finds IcRN about 20 % below the reference for Nb(30)/Py(3) and widened Ic(H) patterns with no hysteretic shift below 4 K and a temperature-dependent shift above [C-001].

**Alternatives.** Magnetic flux from the Py magnetization at nominal zero field (µ0M ≈ 1 T, 3 nm, 10 µm gives of order 10 flux quanta if single-domain); wafer-to-wafer barrier differences.

**Standard practice.** Ic(H) of Sample B and a matched reference (P-11, P-13). (Checklist: P-4, P-11, P-13.)

**Strongest reading.** Some reduction from the Py layer is likely, supported by [34]; the 30 % figure cannot be assigned to proximity suppression.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001
- **Would settle it:** Ic(H) patterns of Sample B at several temperatures and a same-wafer reference.
- **Summary:** A Py effect is likely but its size and origin are not isolated.

### B-03: Proximity-supported tail above 6 K

**Claim (verbatim).** "above it the s interlayer no longer sustains an autonomous condensate, but the right Nb electrode remains superconducting up to approximately 8 K and transmits anomalous correlations through Py into the intermediate layer." (Sec. III)

**Internal evidence.** The interlayer scale of 6 K is taken from [62]; no film from these wafers is measured. The model assumes it (Tc,s = 6 K) and then shows correlations above it. The reviewer re-solved Eqs. (1)-(8) with Tc,s = Tc = 8 K and dF/ξ = 0.25, heff = 5.8, γB = 0.40, ζI = 0.73: RMSE 7-12 µV against Fig. S1 data (sensitive to parameter rounding), against 26 µV for the published parameters in the same solver (14 with ζI refitted; the paper quotes 15).

**Literature.** Nb films of 28-34 nm in another study have Tc = 8.0-8.6 K [C-004]; a 25 nm film from a different one has 6.5 K [C-005], so the value depends on the film.

**Alternatives.** An interlayer with Tc near 8 K, whose IcRN falls below the reference through pair breaking, gives the same curve. Magnetic-flux changes with temperature [C-001] are a further route.

**Standard practice.** Measure the interlayer Tc on these films; test parameter uniqueness (P-14, P-15). (Checklist: P-5, P-14, P-15.)

**Strongest reading.** IcRN stays finite up to 7.5 K, the outer Nb electrode is superconducting there, and the model gives a tail carried by correlations through Py if Tc,s = 6 K. That the interlayer has no condensate of its own above 6 K is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; Table S1; Sec. III; C-004; C-005
- **Would settle it:** Tc of an Nb(30 nm) film from the same deposition, with and without Py.
- **Summary:** The tail is real; the data also fit with no 6 K interlayer scale.

### B-04: Intrinsic interlayer scale

**Claim (verbatim).** "An isolated 30-nm Nb film has a critical-temperature scale close to 6 K [62]" (Sec. III)

**Internal evidence.** No Tc measurement of these films is shown.

**Literature.** [62] could not be opened [C-006]. A 2017 study with overlapping authors reports 6.5 K for a 25 nm Nb film [C-005]; another reports 8.0-8.6 K at 28-34 nm [C-004].

**Alternatives.** Tc set by deposition conditions, which differ between laboratories.

**Standard practice.** Tc measured on the films used. (Checklist: P-15.)

**Strongest reading.** Whether [62] reports this value, and for which films, could not be judged. Other films show that Tc of thin Nb depends on deposition.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-004; C-005
- **Would settle it:** R(T) of a witness film.
- **Summary:** [62] could not be opened, and no Tc of these films is measured.

### B-05: Model reproduces scale and tail

**Claim (verbatim).** "the self-consistent solution reproduces both the low-temperature scale and the measured 5.5– 8 K tail." (Sec. IV)

**Internal evidence.** The reviewer's re-solution with Table S1 gives 1.15, 1.01, 0.50, 0.20, 0.051, 0.015 mV at 0.3, 3, 5, 6, 7, 7.5 K, close to Fig. S1. Measured IcRN is zero at 7.6 K and above, so the tail is 5.5-7.5 K. Fig. 2b stops at 7 K.

**Literature.** No outside source.

**Alternatives.** A four-parameter fit (dF/ξ, heff, γB, ζI) to one curve.

**Standard practice.** Fitting procedure and code (P-8). (Checklist: P-2, P-8.)

**Strongest reading.** The fit describes the data from 0.3 to 7.5 K to a few tens of µV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1; Table S1
- **Would settle it:** Plot all S1 points in Fig. 2b and give the range as 5.5-7.5 K.
- **Summary:** Reproduced; the data tail ends near 7.5 K, not 8 K.

### B-06: Line in Fig. 2b

**Claim (verbatim).** "The magenta line is the self-consistent result for Sample B" (Fig. 2 caption)

**Internal evidence.** The Fig. 2b line passes through each data point, with 0.96 mV at 3 K, while the Fig. S1 curve is near 0.99 mV at 3 K and misses the points at 2-4 K by 0.02-0.04 mV. The reviewer's solution (1.01 at 3 K with ζI=0.73) agrees with S1, not Fig. 2b.

**Literature.** No outside source.

**Alternatives.** A different parameter set or interpolation used in Fig. 2b.

**Standard practice.** Plot the computed curve on a fine temperature grid. (Checklist: P-3.)

**Strongest reading.** Fig. S1 shows the model; the Fig. 2b line does not match it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. S1
- **Would settle it:** Replace the line with the Fig. S1 curve.
- **Summary:** Fig. 2b line differs from the Fig. S1 model curve.

### B-07: Switching voltage as independent signature

**Claim (verbatim).** "The progressive deviation of the temperature dependence of the switching voltage Vswitch from the SIsS value as T approaches T ∗ [Fig. 2(c)] provides an independent signature of the same crossover." (Sec. III)

**Internal evidence.** In Fig. 2c the reference Vswitch also falls below its gap voltage, at higher T. Vswitch is where the load line meets the quasiparticle branch after switching at Ic, so it drops as Ic falls; it is not independent of IcRN(T). It departs from 2Δ/e from about 4-5 K, below T*.

**Literature.** No outside source.

**Alternatives.** Lower Ic and higher damping as T rises.

**Standard practice.** A spectroscopic measure independent of Ic. (Checklist: P-6.)

**Strongest reading.** Vswitch of B falls earlier than the reference's, as its Ic does.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** An independent probe of the interlayer gap versus temperature.
- **Summary:** Vswitch tracks Ic and is not independent evidence; no conclusion rests on it alone.

### B-08: Exponential decay after crossover

**Claim (verbatim).** "Correspondingly, the temperature dependence evolves from a tunnel-like behavior consistent with the Ambegaokar-Baratoff relation [50, 51] to an exponential decay of the Ic RN product, characteristic of weak-link transport." (Sec. I)

**Internal evidence.** From Fig. S1 data, the logarithmic slope of Sample B is about -0.8 /K (6-6.5 K), -1.4 (6.5-7 K), -2.3 (7-7.3 K) and -5 /K (7.3-7.5 K). The decay steepens toward a zero near 7.6 K; it is not exponential.

**Literature.** No outside source needed.

**Alternatives.** Ordinary approach to a transition temperature.

**Standard practice.** A log plot with fit. (Checklist: P-2.)

**Strongest reading.** IcRN of B bends downward and vanishes near 7.6 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Would settle it:** A semilog plot of IcRN(T).
- **Summary:** Sample B data are not exponential.

### B-09: Temperature-driven crossover

**Claim (verbatim).** "a temperature-driven crossover (Sample B)" (Sec. V)

**Internal evidence.** The ratio IcRN(B)/IcRN(reference) is about 0.69 at low T, 0.57 at 5 K, 0.36 at 6 K and 0.21 at 7 K: B departs increasingly from the reference. The model's pair potential falls smoothly with no separate regime boundary (Fig. S3b).

**Literature.** Regimes in SIsFS junctions are predicted by [46] [C-003]; [34] treats Nb(30 nm) junctions as tunnel-dominated up to 6 K [C-001].

**Alternatives.** A lower Tc of the SIsFS electrode than of the reference (fitted gap Tc 7.7 vs about 8.2 K); temperature-dependent flux from Py.

**Standard practice.** Matched reference and Ic(H). (Checklist: P-4, P-5, P-11.)

**Strongest reading.** Sample B's IcRN departs from the reference above about 4 K; that this is a change of transport regime is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. S3; C-001
- **Would settle it:** Ic(H) and current-phase relation versus temperature.
- **Summary:** Departure from the reference is shown; a regime change is inferred.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-09
- Registry changes made in this phase: none
