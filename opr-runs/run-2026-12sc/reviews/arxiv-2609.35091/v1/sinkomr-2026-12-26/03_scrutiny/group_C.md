# Phase 3: Group C, transport

### C-01: Tc up to about 14.8 K

**Claim (verbatim).** "yielding NbN thin films with Tc up to about 14.8 K, narrow transition widths, and high upper critical fields" (Introduction, p. 3)

**Internal evidence.** Fig. 2a: S3 and S4 reach zero resistance near 14.7 K with midpoints 14.77 and 14.84 K, matching Table 1 (14.79 and 14.84 K). The criterion is not stated, but the values agree with a 50% criterion for all five films.

**Literature.** Room-temperature values of 14.5 K [C-001], 15.7 K (index summary only, unverified, C-006) and 16 K for unheated single-crystal films [C-005] exist.

**Alternatives.** Onset versus zero-resistance criterion moves Tc by about 0.1–0.2 K.

**Standard practice.** State the criterion and uncertainty (P-13).

**Strongest reading.** Films with Tc of 14.6–14.9 K are obtained.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Table 1
- **Summary:** The transitions near 14.8 K are shown.

### C-02: gain over the conventional film

**Claim (verbatim).** "the NbN film deposited with 8% N2 achieves a Tc of about 14.8 K, significantly exceeding the 12.4 K obtained from the conventionally sputtered counterpart" (Results, p. 4)

**Internal evidence.** The "counterpart" (S1) was grown at 17% N2, not 8%. It is the only conventional film measured. At matched 17% N2 the ion-assisted film has Tc 8.22 K, below the conventional 12.44 K.

**Literature.** Conventional ambient-temperature sputtering has reached 14.2 K [C-004] with optimized gas composition.

**Alternatives.** The conventional process here may simply not be at its optimum N2.

**Standard practice.** Compare each process at its own optimum, established by a series (P-4).

**Strongest reading.** The best ion-assisted film exceeds the one conventional film by 2.4 K; this is not a same-condition or optimum-to-optimum comparison.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; C-004
- **Would settle it:** Tc versus N2 for conventional films in this chamber.
- **Summary:** The comparison is across different N2 settings, with one conventional film.

### C-03: normal-state behaviour and sharp drop

**Check.** All five curves rise on cooling and drop to zero. The 5% film plateau is 1.16 in Fig. 2a but 1.08 at 17 K in Fig. 2b, and it reads about 1.04 at 300 K in Fig. 2b although normalized to 300 K; other films agree between panels within 0.03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Replot both panels from one data file.
- **Summary:** Transitions are shown; the 5% curve differs between panels.

### C-04: Regions I and III have low Tc

**Check.** S5 (5%) 8.44 K and S2 (17%) 8.22 K against 12.4–14.8 K for the others. The 10% film has no XRD shown, so its region is assumed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Table 1
- **Summary:** The Tc ordering is shown.

### C-05: sensitivity to ion energy and nitrogen

**Check.** Tc varies with N2 among ion-assisted films. Ion energy was held at one setting, so no sensitivity to it, or interplay, is measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** An ion-energy series.
- **Summary:** Only the nitrogen dependence was measured.

### C-06: 10% film in field

**Claim (verbatim).** "Notably, the film retains a high critical temperature of about 14.8 K in zero field and maintains a Tc of 12.1 K even under an applied field of 9 T" (Results, p. 4, Fig. 3a (film stated as 10% N2))

**Internal evidence.** Fig. 3a midpoints are 14.84 K (0 T) and 12.10 K (9 T), matching the numbers. At all ten fields they equal the 8% N2 series of Fig. 3b within 0.01 K; the 10% series reads 14.76 and 12.20 K. The Fig. 3a normal state, R/R(300 K) = 1.04–1.05, also matches the 8% film of Fig. 2 (1.06), not the 10% film (1.51).

**Literature.** Not needed.

**Alternatives.** The Fig. 3a label and text are wrong, or the 8% and 10% labels are exchanged in Fig. 3b. Either way the two series differ by at most 0.1 K and give 45 and 47 T, so high in-field performance holds for both films.

**Standard practice.** One specimen identity per data set (P-2).

**Strongest reading.** The stated values belong to the data plotted in Fig. 3b as the 8% film.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a against Fig. 3b, Fig. 2a, Table 1
- **Would settle it:** The raw R(T,B) files with sample labels.
- **Summary:** The Fig. 3a data are those plotted as the 8% film in Fig. 3b, not the stated 10% film.

### C-07: Hc2(0) about 47 T

**Claim (verbatim).** "Fitting the experimental data (FIG. 3b) yields an extrapolated upper critical field Hc2(0) ≈ 47 T." (Results, p. 4, Fig. 3b)

**Internal evidence.** Fitting the 10% series of Fig. 3b with the stated formula, Tc free, gives 47.4 T, so the number is reproduced (the 8% series gives 45 T, as in Table 1). Data reach only 9 T, T/Tc ≈ 0.83. The formula sets Hc2(0) = Tc·|dHc2/dT| near Tc.

**Literature.** The standard dirty-limit WHH estimate is 0.69·Tc·|dHc2/dT| [C-007], used for ion-assisted NbN in ref. 13 [C-001]. With the same points (slope 3.5 T/K, range 3.05–4.1 over subsets) it gives about 35 T (31–42 T). Spin-paramagnetic limiting (BCS 1.84 Tc = 27 T) is not discussed, though NbN is strong-coupled and can exceed it.

**Alternatives.** Model choice alone changes Hc2(0) by about 1.3 times.

**Standard practice.** Give the criterion, model dependence and uncertainty (P-14).

**Strongest reading.** Hc2(0) of several tens of tesla, about 30–50 T depending on the extrapolation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-007
- **Would settle it:** Pulsed-field or high-field data below T/Tc = 0.5.
- **Summary:** 47 T is one model choice; WHH gives about 35 T.

### C-08: coherence length

**Check.** sqrt(2.068e-15 Wb / (2π·47 T)) = 2.65 nm, correct. With the WHH value of 35 T it is 3.1 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-007
- **Would settle it:** Same as C-07.
- **Summary:** Arithmetic is right; the input is model-dependent.

### C-09: homogeneity from coherence length

**Check.** A short coherence length indicates scattering or small intrinsic ξ; it carries no information on spatial homogeneity, and none is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Local tunnelling spectroscopy or a measured, criterion-defined ΔT series.
- **Summary:** ξ does not measure homogeneity.

### C-10: 0.065 K width against S1

**Claim (verbatim).** "an exceptionally narrow transition width (ΔT = 0.065 K). This transition width is significantly smaller than that of the film deposited without ion beam assistance (S1)" (Results, p. 5, Table 1)

**Internal evidence.** ΔT is not defined. Fig. 2a has points 0.10–0.16 K apart through the transitions; linear-interpolation widths for S3 and S1 are 0.16 and 0.14 K (10–90%), 0.07 and 0.09 K (25–75%), so their order depends on the criterion. The 8% film gives 0.125 K (10–90%) in Fig. 2a but 0.17 K in Fig. 3a (see C-06), a difference as large as that at issue.

**Literature.** Ref. 11 [C-010] and ref. 13 [C-001] state 90–10% widths.

**Alternatives.** A 25–75% criterion gives values near Table 1 for S1 and S3, but such widths lie inside one temperature step and are set by interpolation.

**Standard practice.** State the criterion, sample the transition finely, give repeat scatter (P-13).

**Strongest reading.** S1 and S3 both have sharp transitions, of order 0.1 K; their order is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 3a, Table 1
- **Would settle it:** Fine-step R(T) of S1 and S3 with a stated criterion, repeated.
- **Summary:** The data do not resolve 0.065 K against 0.092 K.

### C-11: narrowing relative to conventional sputtering

**Claim (verbatim).** "Compared with conventional reactive sputtering, ion beam-assisted growth yields a substantial narrowing of the transition width at the superconducting temperature" (Abstract)

**Internal evidence.** Table 1: conventional 0.092 K; ion-assisted 0.418 (17%), 0.065 (10%), 0.091 (8%), 0.133 K (5%). At the only matched N2 setting (17%) ion assistance broadens the transition 4.5 times. Three of four ion-assisted films are equal to or broader than the conventional one; the fourth rests on C-10.

**Literature.** Not needed.

**Alternatives.** The authors can reply that the comparison is meant at optimum N2 (p. 5: non-optimized S2 and S5 are broadened). The conventional optimum was not located, and differences of 0.03 K can come from criterion, temperature step or film-to-film scatter.

**Standard practice.** Matched or optimum-to-optimum comparison with replicates (P-4, P-9).

**Strongest reading.** No general narrowing is shown; no narrower form survives the plotted data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 2a
- **Would settle it:** Replicated ΔT for conventional and ion-assisted N2 series.
- **Summary:** At matched N2 the ion-assisted film is 4.5 times broader.

### C-12: narrower than literature

**Check.** No reference, value or criterion is given. Widths of 0.075–0.105 K are reported for 50 nm NbN on AlN-buffered Si at 400 °C [C-010], different conditions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-010
- **Would settle it:** A table of literature widths with criteria and conditions.
- **Summary:** No comparison values are given.

### C-13: simultaneous optimization of Tc, Hc2 and width

**Claim (verbatim).** "energy-selective ion beam control enables simultaneous optimization of Tc, Hc2, and ΔT" (Results, p. 5)

**Internal evidence.** Table 1: among ion-assisted films, S3 combines near-highest Tc, the highest Hc2(0) and the narrowest ΔT. Against the conventional film, Tc is higher at 8–10% N2, Hc2(0) is lower (47 and 45 T against 51 T, which p. 5 acknowledges), and the ΔT gain is unresolved (C-10).

**Literature.** Not needed.

**Alternatives.** Hc2 differences of 10% are within the extrapolation uncertainty (C-07).

**Standard practice.** Optimization needs a parameter series.

**Strongest reading.** Ion-assisted films at 8–10% N2 combine a higher Tc than the one conventional film with somewhat lower, comparably high Hc2(0); a joint gain in all three is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Series with replicates for all three quantities.
- **Summary:** Tc improves at 8–10% N2, but Hc2 is highest in the conventional film and the width gain is unresolved.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
