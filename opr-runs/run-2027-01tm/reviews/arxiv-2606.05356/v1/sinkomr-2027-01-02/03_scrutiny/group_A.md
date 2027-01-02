# Group A: device and superconductivity

### A-01: critical temperature

**Check.** The criterion is stated and the value matches Fig. 2c. No uncertainty and one contact pair (P-3, P-22); nothing later depends on that precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Value and criterion are stated and match the map; no uncertainty is given.

### A-02: zero resistance

**Claim (verbatim).** "Linecuts of Rxx as a function of density at T = 28 mK confirm that the resistance of the CSC drops to zero to within experimental noise (Fig. 2b)." (Sec. III, Fig. 2b)

**Internal evidence.** Fig. 2b shows Rxx falling to zero. Fig. S7 shows dV/dI maps with values down to about -10^3 ohm (B4-B5), and some contact pairs without superconductivity; Fig. S12 shows four-terminal resistance down to about -8 kΩ in nearby gate space. Fig. 2e closely resembles the B3-B4 map of Fig. S7e, which has a negative region at positive B; its colour scale renders negative values dark, like zero.

**Literature.** Negative four-terminal resistance is a known consequence of current redistribution in inhomogeneous or ballistic channels; no source was opened for this, so it is not relied on.

**Alternatives.** Current redistribution between percolating regions can give near-zero or negative voltage on one pair. Critical-current behaviour (A-05), dome shape with T and B (A-01, A-06) argue for superconductivity; contact dependence is not explained by measurement.

**Standard practice.** Reporting the most negative value and showing dV/dI on a signed colour scale for all pairs used (P-15, P-27). Needed for a clean zero-resistance statement; not for the existence of the dome.

**Strongest reading.** Rxx vanishes within noise on the pair shown, over a dome in (n, D, T, B).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. S7; Fig. S12
- **Would settle it:** dV/dI(Idc) line cuts with signed axis for every contact pair, and reciprocity (current and voltage contacts exchanged).
- **Summary:** Rxx reaches zero on the pair shown, but large negative dV/dI on other maps and pair-dependent behaviour are not discussed.

### A-03: streaks

**Check.** Field training points to time-reversal-breaking domains. Fig. S4a sweeps n at fixed D and S4b sweeps D at fixed n, so sweep direction and trapped flux change together, and 'completely suppressed' is not isolated from that. The same fast axis and field with only the sweep order changed would separate them (P-8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; Sec. S4
- **Would settle it:** The same map taken with both sweep orders at identical field history.
- **Summary:** Field training supports a magnetic origin; full suppression and the role of sweep direction are not cleanly shown.

### A-04: anomalous Hall response

**Check.** Hysteresis in the antisymmetrized Rxy above Tc is direct evidence of time-reversal breaking. Fig. 2f gives no (n, D), so 'superconducting and adjacent region' rests on the text (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Summary:** Hysteretic antisymmetrized Hall signal above Tc is shown; its density and displacement field are not stated.

### A-05: critical-current oscillations

**Check.** About three periods of 30 mT in a -100 to -8 mT window, small modulation. Area (h/2e)/30 mT = 6.9e-2 µm², side 263 nm, agrees with the paper. 'Consistent with' is the right strength; a longer field range would fix the period better (P-28).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; Fig. S8
- **Summary:** Periodic modulation over a few periods supports the cautious wording; 30 mT gives 0.069 µm², as stated.

### A-06: critical field

**Claim (verbatim).** "Superconductivity remains stable up to an upper critical magnetic field ≈ 0.4 T (Fig. 2d), comparable to the previous report [1]." (Sec. III; Sec. VI)

**Internal evidence.** Fig. 2d shows the dome suppressed by about 0.4 T at D = 1.00.

**Literature.** The preprint version of [1] reports tetralayer SC1 zero resistance persisting to about 0.6, 0.8 and 1 T in different devices, and up to 1.4 T in pentalayer [C-001]; its criteria differ from map to map. The published Nature version was not opened and may differ. Tc there is 160-300 mK against 175 mK here.

**Alternatives.** Device-to-device variation, different D, different resistance criterion.

**Standard practice.** State the compared numbers and criteria (P-3, P-16).

**Strongest reading.** Bc ≈ 0.4 T here, the same order as, and lower than, the preprint values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** Quote both values with their resistance criteria.
- **Summary:** 0.4 T is shown here, but the cited preprint reports larger critical fields, about 0.6 to 1 T for tetralayer devices.

### A-07: critical field expected for chirality

**Claim (verbatim).** "On theoretical grounds, a large upper critical field is expected for a chiral superconductor, as the orbital magnetic moment [31] of a chiral superconductor can gain energy in a magnetic field, compensating for the loss of condensation energy." (Sec. III)

**Internal evidence.** None beyond the citation.

**Literature.** Zhu and Huang find that superconductivity "can either enhance or suppress the normal-state orbital magnetization, depending sensitively on the band structure" [C-004]; in the simply connected case it suppresses. A large Bc is therefore not generically expected from chirality.

**Alternatives.** A short coherence length gives a large orbital Bc2 without chirality: xi = sqrt(Phi0/(2 pi Bc2)) = 29 nm for 0.4 T.

**Standard practice.** State the condition under which the expectation holds.

**Strongest reading.** For some band structures a chiral state's moment can raise Bc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A calculation of the condensate moment for the R4G band structure at the relevant D.
- **Summary:** The cited work says superconductivity can enhance or suppress the orbital magnetization depending on the band structure.

### A-08: origin of contact dependence

**Check.** Main text: mesoscopic disorder. Fig. S7 caption: competing phases 'and not to the spatial disorder in the channel'. The hole-side comparison (S9) also changes source and drain (T1, B6 instead of B1, B7), so it does not isolate contact quality (P-6, P-16).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Fig. S7 caption; Fig. S9
- **Would settle it:** Hole-side and CSC data with identical current and voltage contacts, and one stated interpretation.
- **Summary:** The S7 caption attributes the variation to competing phases rather than disorder, and the hole-side control uses other current contacts.

## Group A summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06 (used by E-02)
- Registry changes made in this phase: none
