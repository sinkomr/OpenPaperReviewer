# Group D: Transients and impedance

### D-01: decay times as lifetimes

**Claim (verbatim).** "The decay times, extracted from TPV and TPC, are interpreted as the recombination lifetime (τrec) and the charge extraction time (τext), respectively" (Sec. 3, p.12)

**Internal evidence.** No bias light, load resistance, fit or capacitance is given. The TPV decay times order as the zero-bias resistances of Fig. S2 do (Gr > 600 kohm arc, trilayer 100 kohm, PP 4.6 kohm), as an RC discharge would.

**Literature.** Kiermasch et al. argue that many electrically measured lifetimes are dominated by the decay of spatially separated charge, not recombination [C-007]. Refs [4], [11], [13], [14] were not opened for this. The paper says the TPV trend agrees with junction quality, yet PP/n-Si has both the shortest decay and the highest Voc.

**Alternatives.** RC discharge through shunt and junction: 100 kohm x 1 nF = 0.1 ms; 1 Mohm x 1 nF = 1 ms (capacitance assumed). These are the observed scales.

**Standard practice.** Small perturbation on bias light, light-intensity series, comparison with RC (P-15).

**Strongest reading.** The decays give relative open-circuit and short-circuit response times of the devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. S2; C-007
- **Would settle it:** TPV versus bias light intensity, with measured capacitance.
- **Summary:** The identification with recombination lifetime is not tested and an RC explanation fits the ordering.

### D-02: TPV times

**Claim (verbatim).** "the TPV responses reveal that the Gr/n-Si cell exhibits the longest τrec of several milliseconds, while the PP/n-Si cell shows the shortest, on the order of tens of microseconds." (Sec. 3, p.12, Fig. 3a)

**Internal evidence.** Fig. 3a (the TPV panel; the caption swaps (a) and (b)): 1/e times read about 1.5-2 ms (Gr), 0.4 ms (trilayer), under 0.1 ms (PP). No fit is given.

**Literature.** None.

**Alternatives.** Non-exponential decay makes any single time depend on definition.

**Standard practice.** Fitted times with uncertainty (P-6).

**Strongest reading.** The order Gr > trilayer > PP is clear; Gr is of order a few ms and PP tens of microseconds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Report the fit model and times.
- **Summary:** Ordering holds; numbers are unfitted.

### D-03: three orders of magnitude

**Claim (verbatim).** "τext values on the order of several microseconds—approximately three orders of magnitude shorter than the corresponding TPV values" (Sec. 3, p.12)

**Internal evidence.** The text gives PP/n-Si a TPV time of tens of microseconds and TPC times of "several microseconds" (Fig. 3b reads about 1 microsecond). The ratio is then at most about 100, one to two orders of magnitude, not three. It is about three only for the other two cells.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Consistent numbers (P-8).

**Strongest reading.** TPC is much faster than TPV in all three; by about three orders for Gr/n-Si and nearly so for the trilayer.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, p.12; Fig. 3a,b
- **Would settle it:** Fitted times.
- **Summary:** The paper's own PP/n-Si values differ by far less than 1000.

### D-04: conductivity enhancer

**Claim (verbatim).** "The PEDOT:PSS-based devices display faster charge extraction than the Gr/n-Si cell, consistent with their lower RS values, reflecting the high conductivity of PEDOT:PSS." (Sec. 3, p.12; Abstract; Conclusions)

**Internal evidence.** Fig. 2c slopes give Rs 5.3 (Gr) against about 1.0 and 1.2 ohm cm2 (coated), and Fig. 3b shows faster current decay for the coated cells.

**Literature.** No conductivity or sheet-resistance value is reported; the abstract of ref [23] compares conductivity across PEDOT:PSS grades [C-017], not in these devices.

**Alternatives.** Faster TPC could also reflect a smaller RC from other causes; the Rs result does not depend on it.

**Standard practice.** Sheet resistance would be a direct test (optional).

**Strongest reading.** Adding PEDOT:PSS lowers the series resistance of the graphene cell.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. 3b
- **Summary:** The series resistance drop is shown by two measurements.

### D-05: graphene suppresses losses

**Claim (verbatim).** "effectively suppressing the elevated interfacial recombination rates and parasitic leakage currents typically induced by direct polymer–silicon contact." (Conclusions, p.16)

**Internal evidence.** Below about 0.4 V the trilayer dark current is well below that of PP/n-Si (Fig. 2b; about 15 times lower at -1 V), and its RSH is about 20 times higher (Fig. S2). The recombination part rests on TPV (D-01). The trilayer Voc is lower than PP/n-Si (0.43 vs 0.51 V), which is not what reduced recombination alone would give.

**Literature.** None.

**Alternatives.** Graphene may block a shunt path or change the barrier rather than passivate interface states; one cell per type.

**Standard practice.** Replicates, lifetime by an optical method, C-V (P-4, P-10).

**Strongest reading.** The trilayer cell shows lower dark leakage than the PP/n-Si cell.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2a,b; Fig. S2
- **Would settle it:** Photoluminescence-lifetime imaging with and without graphene, on several samples.
- **Summary:** Lower leakage is shown for one pair; suppressed interfacial recombination is not isolated.

### D-06: shunt resistances

**Check.** Fig. S2c: semicircle diameter about 100 kohm, against about 4.6 kohm for PP/n-Si (Fig. S2b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3, p.11, Fig. S2
- **Summary:** Read directly from the Nyquist plot.

### D-07: leakage as evidence of impermeability

**Claim (verbatim).** "this enhancement in RSH in the PP/Gr/n-Si cell, compared to that of the PP/n-Si cell, provides evidence of the impermeability of the graphene sheet." (Sec. 3, p.11)

**Internal evidence.** The impedance data are taken at one time on each device. They show a higher zero-bias resistance, an electrical property, and involve no water or permeation measurement and no time dependence.

**Literature.** CVD graphene has been found to be a poor long-term barrier against oxidation of copper [C-004].

**Alternatives.** A higher resistance follows from a different junction (graphene/Si instead of polymer/Si) whether or not the film is permeable.

**Standard practice.** Permeation or water-uptake test (P-5).

**Strongest reading.** Graphene raises the junction resistance relative to direct polymer contact.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2; Sec. 3, p.11; C-004
- **Would settle it:** Water-permeation or humidity-step measurement on the transferred film.
- **Summary:** Leakage resistance does not measure impermeability.

### D-08: conformal vdW contact

**Claim (verbatim).** "The conformal graphene interlayer establishes a high-quality van der Waals contact with the n-Si substrate" (Conclusions, p.16)

**Internal evidence.** SEM cannot show conformality of a monolayer (A-03). Silicon carries an intentionally grown native oxide, so contact is graphene/oxide/Si. The diode ideality from the paper's plots ranges from about 1.6 to 3.7 (B-07, B-09).

**Literature.** Ref [9] reports near-unity ideality for other Gr/n-Si cells [C-002]; it does not characterise these.

**Alternatives.** Wrinkles, tears and residue after wet transfer.

**Standard practice.** Coverage and interface characterisation (TEM, mapping) (P-7).

**Strongest reading.** Graphene/Si junctions formed and rectify, with much lower dark current than PEDOT:PSS/Si.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Fig. 2b,c
- **Would settle it:** Interface TEM and graphene coverage mapping.
- **Summary:** A working junction is shown; its conformality and high quality are not.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-06
- Registry changes made in this phase: none
