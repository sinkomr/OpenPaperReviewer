# Phase 3: Group E

### E-01: Twofold at zero noise

**Check.** Fig. 9a,c: DQ R* ≈ 5.3 mT^-1 against 2.65 mT^-1 for f1,1 at zero noise; f2,2 at 17.2 MHz is slightly lower (F* ≈ 95 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Simulation output shows the factor.

### E-02: Noise resilience of f2,2 near A1

**Claim (verbatim).** "We attribute the apparent magnetic noise resilience of F⋆(2,2) at 17.2 MHz to its spectral proximity to the first anticrossing A1" (Sec. IV B 1, p. 17-18)

**Internal evidence.** Fig. 9d shows F* of f2,2 at 17.2 MHz at about 12 % at 50 kHz against 2-3 % for the other two, so the resilience is in the model. The attribution to dressed-state hybridization is argued; the mixing angle θ at the operating points is not reported and no run isolates it.

**Literature.** References [89]-[93] on dressed-state protection were not opened; no verdict rests on them.

**Alternatives.** Drive-induced slope changes or a different optimum B1 near the crossing could give part of the effect.

**Standard practice.** P-16.

**Strongest reading.** In the simulation f2,2 at 17.2 MHz loses its advantage more slowly; hybridization is the likely reason.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9d
- **Would settle it:** Report θ and repeat the noise sweep with the third level removed.
- **Summary:** Effect is shown; mechanism is argued without θ.

### E-03: F* under electric noise at 15 MHz

**Check.** Fig. 10b: the three values stay between about 97 and 100 % up to 50 kHz. This is because R of f1,1 and of the DQ lines fall together.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10b
- **Summary:** Read from Fig. 10b.

### E-04: g-factor trends against F* trends

**Claim (verbatim).** "the curves follow the same trends as the DQ-enhancement factors in Fig. 10(b) and (d)." (Sec. IV B 2, p. 19)

**Internal evidence.** At 17.2 MHz g(2,2) falls about 13 % and F*+1 about 12 % (Figs. 10d, 11b): consistent. At 15 MHz the order is reversed: g(2,2) falls about 1.9 % (3.991 to 3.916) and g(2,0) about 0.15 % (4.006 to 4.000), while F* of B2,0 falls more (98.9 to 97.0 %) than F* of f2,2 (99.7 to 98.5 %).

**Literature.** None needed.

**Alternatives.** F* also depends on contrast and on the f1,1 reference, which g_eff does not contain.

**Standard practice.** P-9.

**Strongest reading.** The g-factor follows F* for f2,2 at 17.2 MHz, not for all lines at 15 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 10b, 11a
- **Would settle it:** Restrict the statement to 17.2 MHz or plot g_eff against F* + 1.
- **Summary:** Holds at 17.2 MHz, not for the ordering at 15 MHz.

### E-05: Electric-field equivalent of 1 kHz

**Claim (verbatim).** "1 kHz standard deviation of electric noise might correspond to ≈ 1 kV/cm standard deviation in electric fields" (Sec. IV B 2, p. 18)

**Internal evidence.** With the stated d∥ ∼ 100 Hz cm/V, E = 1000 Hz / (100 Hz cm/V) = 10 V/cm, not 1 kV/cm.

**Literature.** The cited source, Falk et al., gives d∥ = 2.65 and 1.61 Hz cm/V for the c-axis (C3v) divacancies PL1 and PL2 (0.96 for PL6), and about 30 Hz cm/V for d⊥ of basal ones [C-001]. With 2.65, 1 kHz corresponds to about 380 V/cm. The quoted 100 is not in the source for this component (preprint version read).

**Alternatives.** No reading of the two stated numbers gives 1 kV/cm.

**Standard practice.** P-10.

**Strongest reading.** 1 kHz corresponds to some hundreds of V/cm if V_Si resembles the c-axis divacancy, which is unmeasured.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (112) text; C-001
- **Would settle it:** Correct d∥ and the conversion.
- **Summary:** Arithmetic and the cited source both disagree.

### E-06: Enhancement attributed to the A1 anticrossing

**Claim (verbatim).** "We attribute this to its spectral proximity to the A1 anticrossing and the ensuing emergence of the dressed state |+⟩" (Sec. IV C, p. 19; Sec. V)

**Internal evidence.** The crossing is at 17.5 MHz. If proximity raised the responsivity, f2,2 should gain at 17.2 MHz relative to 15 MHz. It does the opposite: 8.26 (15 MHz) against 6.94 %/mT (17.2 MHz) at 30 dBm, and 7.50 against 6.25 at 25 dBm (Tables II, III). The paper's simulation at 15 MHz gives all three DQ lines the same R* and F* within a few points at every magnetic-noise level (Fig. 9a,b), so it predicts no special advantage where the 32 % was measured. The paper notes the frequency trend (p. 19) and offers untested reasons: insufficient power, or electric noise.

**Reply from the paper.** Sec. IV C calls the 30 dBm values of F* for f2,2 lower bounds, so the frequency ordering might reverse with more power. A bound that cannot order the two frequencies also cannot support the attribution.

**Literature.** None needed.

**Alternatives.** A different contrast and width of the two-photon line at its drive power; power broadening differing between lines; field-dependent broadening that penalizes the 3.04 mT reference; drive loss at 17.2 MHz from the filter (A-04). None is tested.

**Standard practice.** P-5, P-8: a frequency series across 13-22 MHz at matched Rabi frequency.

**Strongest reading.** f2,2 lies near A1, and the model predicts some protection there at 17.2 MHz; the cause of the 15 MHz gain is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables I-III, Fig. 9a,b
- **Would settle it:** R* of f2,2 at several frequencies through A1 with the RF power bracketed and measured at the coil.
- **Summary:** Measured responsivity is lower closer to the crossing.

### E-07: Decoherence dominated by magnetic noise

**Claim (verbatim).** "we conclude that the decoherence of the silicon vacancy ensemble in the isotopically-purified sample is most likely dominated by magnetic noise" (Sec. IV C, p. 19)

**Internal evidence.** The support is 'qualitative agreement' between measured and simulated responsivities. The paper also reports that they differ by about tenfold (0.06 against 0.6 mT^-1 at the largest noise simulated), that f2,1 at 17.2 MHz defies both noise models, and that the 15 against 17.2 MHz ordering opposes the magnetic-noise result. No T2*, noise spectrum or field-dependence measurement is reported. F* ≈ 32 % would need about 10 kHz of noise in Fig. 9b, where R* is about 2.5 mT^-1, thirty times the measured value.

**Literature.** Reviewer estimate: the narrowest f1,1 fit (γ = 19.0 µT at 0 dBm) is a full width of about 1.1 MHz, far above the 50 kHz modelled. Lekavicius et al. found that suppressing strain inhomogeneity gave further large T2* gains in purified material [C-005], so non-magnetic broadening is a live candidate.

**Alternatives.** RF and optical power broadening [C-009] (both enter the B1-optimized model, which still misses the measured values tenfold); strain or electric inhomogeneity in D; transverse noise; field inhomogeneity or current noise of the unshielded coils. None is excluded.

**Standard practice.** P-5, P-17.

**Strongest reading.** The data do not identify the dominant noise source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV C, Figs. 9-10; C-005
- **Would settle it:** T2* by Ramsey, and linewidth against RF power and static field, for SQ and DQ lines.
- **Summary:** Data and model disagree by an order of magnitude; no noise measurement.

### E-08: Magnetic noise limits DQ enhancement

**Claim (verbatim).** "our theoretical calculations determined that, while both magnetic and electric noise degrade magnetic field sensitivity, magnetic noise is the primary barrier limiting double-quantum-enhanced sensitivity." (Sec. V, p. 20)

**Internal evidence.** Inside the model this holds: Gaussian B noise takes F* from 100 % to a few per cent by 50 kHz (Fig. 9), longitudinal electric noise of equal size leaves it near 100 % except for f2,2 at 17.2 MHz (Fig. 10). The model has two slow noise terms, swept over 0-50 kHz, on lines far narrower than measured; power broadening and field inhomogeneity are not varied against it.

**Reply from the paper.** The sentence itself attributes the result to "our theoretical calculations" (Sec. V), and Sec. IV C states the tenfold gap to experiment. The regime caveat remains; the comparison of the two modelled noise sources stands.

**Literature.** Barry et al. list power broadening as limiting cw-ODMR, and note that DQ operation removes longitudinal strain broadening [C-009].

**Alternatives.** What limits the measured enhancement may be neither of the two terms (E-07).

**Standard practice.** P-8, P-17: the conclusion should carry 'in the simulated regime'.

**Strongest reading.** Of the two slow noise sources modelled, magnetic noise reduces the DQ advantage much more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 9-10, Sec. IV C
- **Would settle it:** Simulate at parameters that reproduce the measured linewidths.
- **Summary:** True of the model; not shown for the experiment.

### E-09: Why measured responsivity is tenfold lower

**Check.** Offered as one possibility. No field noise was measured. Power broadening, the assumed T2 = 42 µs (no source given), field inhomogeneity and a different contrast are alternatives that are not examined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV C
- **Would settle it:** Fit the simulation to the measured widths and contrasts.
- **Summary:** A hedged suggestion with no measurement; alternatives untreated.

### E-10: Lindblad treatment may be incomplete

**Check.** The argument rests on one line (f2,1 at 17.2 MHz) from single scans, whose 20 dBm table row does not match its figure (D-07). Fit, filter or drift explanations come before a failure of the Lindblad form; the paper words it as 'could'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV C, Fig. 12b
- **Would settle it:** Repeat f2,1 at 17.2 MHz with a finer power series.
- **Summary:** One unrepeated anomaly cannot test the formalism.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-06
- Registry changes made in this phase: none
