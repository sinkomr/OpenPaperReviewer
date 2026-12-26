# Phase 3: Group E, Magnet-ramp results

### E-01: Aluminium transition in field

**Claim (verbatim).** "Magnet tests showed a distinct superconducting transition for aluminum" (Abstract; Sec. V B, Fig. 9)

**Internal evidence.** Fig. 9: all five modes fall by up to an order of magnitude as the field leaves zero; TM010 settles near 1.8e4, the same as its value above the Al Tc on cooling (18,900).

**Literature.** Not needed.

**Alternatives.** Heating alone: excluded by the return of the temperature to base while Q stays low.

**Standard practice.** Single ramp.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 9, 10
- **Summary:** All modes drop sharply at the first ramp step, with a temperature spike.

### E-02: Gradual degradation from the Nb3Sn mixed state

**Claim (verbatim).** "gradual degradation of quality factor expected for Nb3 Sn in a mixed superconducting state." (Abstract; Sec. V B, Fig. 9)

**Internal evidence.** TM010 falls from about 1.1e4 at 1 T to 10,260 at 6 T (about 2 mΩ of added rod loss).

**Literature.** Flux-flow with pinning [C-002] gives a few mΩ at 6 T for Nb3Sn (Rn B/Bc2 times ω²/(ω²+ωp²), about 4 mΩ).

**Alternatives.** Temperature drift, antenna motion (seen near 4 T), residual niobium, aluminium magnetoresistance; none is separately measured.

**Standard practice.** P-3: one ramp, no down-ramp.

**Strongest reading.** As written ("expected for").

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; C-002
- **Summary:** The slow decline from 1 to 6 T is of the size vortex loss in Nb3Sn would give, though no control separates it from other field effects.

### E-03: Plateau above 1.2 T

**Check.** Fig. 9 supports "largely".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Visible in Fig. 9 for TM010; TE110 still falls by a sizeable fraction.

### E-04: Observed fields versus simulation

**Claim (verbatim).** "The observed critical fields are generally slightly higher than these simulated ranges, but are of similar order" (Sec. V B, p. 14)

**Internal evidence.** Table VI: Al 0 (simulated 0.0096-0.0113 T); Nb3Sn Hc1 0.0054-0.0056 T (0.036-0.043 T); Nb Hc1 0.233-0.318 (0.162-0.193); Nb Hc2 0.557-0.976 (0.382-0.454).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** The niobium values are higher than simulated; the other two are lower.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table VI
- **Would settle it:** Reword, and give the extraction rule for each field.
- **Summary:** Two of the four observed values are higher; Nb3Sn Hc1 is 7 times lower and Al is 0.

### E-05: Observed Nb3Sn critical field

**Claim (verbatim).** "The observed critical fields were extracted from Figure 9 using regimes of consistent Q evolution as well as the temperature and simulation data" (Sec. V B, p. 14, Table VI)

**Internal evidence.** 0.002 T/min × 10 min = 20 mT between S-parameter sets. The quoted Nb3Sn range is 0.2 mT wide and lies below the first sample spacing and below the aluminium Hc. No extraction criterion is stated.

**Literature.** Not needed.

**Alternatives.** A faster local acquisition not described.

**Standard practice.** P-9.

**Strongest reading.** Changes attributed to niobium are seen somewhere in the 0.2-1 T region.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6; Table VI
- **Would settle it:** The individual sweeps and their field values behind each entry.
- **Summary:** One sweep per 10 minutes while ramping 1-2 mT/min samples the field every 10-20 mT, too coarse for a 5.41-5.61 mT window.

### E-06: Antenna jump near 4 T

**Check.** Figs. 9 and 11 both step near 300 h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 9, 11
- **Summary:** A step appears in both Q and coupling at about 300 h.

### E-07: Gain retained at full field

**Claim (verbatim).** "the TM010 mode sees a 1.56 times improvement at full field from the fully normal phase." (Sec. V B, p. 14; Sec. VI)

**Internal evidence.** Recomputed 1.557. The reference is the warm all-normal state, whose rod is far lossier than copper.

**Literature.** Not needed.

**Alternatives.** Coupling correction: loaded Q shows the same order of change.

**Standard practice.** P-9.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table VII, Fig. 9
- **Summary:** 10260/6590 = 1.56; the reference state has normal Nb3Sn and niobium, so it is not a comparison with copper.

### E-08: Gain over all-aluminium prediction

**Claim (verbatim).** "This is also a 1.27 times improvement of the expected Q value of an entirely aluminum cavity system" (Sec. V B, p. 14)

**Internal evidence.** 10260/8000 = 1.28. The same model predicts 4,600 for the normal Nb3Sn state measured at 6,590.

**Literature.** Not needed.

**Alternatives.** Model error of this size alone could produce the factor.

**Standard practice.** P-5.

**Strongest reading.** The measured Q exceeds the model value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables III, VII
- **Would settle it:** Compare with a measured all-aluminium cavity.
- **Summary:** Arithmetic holds (1.28), but it compares a measurement with a simulation that misses the measured normal state by 43%.

### E-09: Rod resistance at 6 T

**Claim (verbatim).** "this implies that Rrod = 7.88 mΩ = 0.47 · R6061Al , but unfortunately would be 2.33 · RCu ." (Sec. V B, p. 14; Sec. VI)

**Internal evidence.** Reproduced 7.88 mΩ with 16.8 mΩ aluminium. With 14.85 mΩ: 10.6 mΩ. With the in-situ aluminium term: 327 × (1/10260 - 4.678e-5 - 0.249e-5) = 15.8 mΩ (4.7 × copper). Assumes the normal aluminium loss is unchanged by 6 T.

**Literature.** Not needed.

**Alternatives.** Aluminium magnetoresistance would raise the aluminium term and lower the rod value; unmeasured. Bringing the rod down to copper would need the aluminium term to rise about 80%; an impurity-dominated alloy should change by far less at 6 T (estimate from recalled values).

**Standard practice.** P-12.

**Strongest reading.** At 6 T the rod is lossier than copper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables II, V, VII
- **Would settle it:** Same state-difference analysis as D-07, with errors, and an aluminium value at 6 T.
- **Summary:** That the rod is worse than copper at 6 T holds, more strongly; the values 7.88 mΩ, 0.47 and 2.33 do not, since the data give about 16 mΩ.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-09
- Registry changes made in this phase: none
