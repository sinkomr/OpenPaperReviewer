# Scrutiny, group C: Nernst collapse and phase diagram

### C-01: Nernst falls below floor on cooling

**Claim (verbatim).** "Across a broad range of normal-state resistance (𝑅𝑅N ) and magnetic fields (𝐵𝐵⊥ ), the Nernst signal collapses upon cooling" (Abstract, p.1)

**Internal evidence.** Figs. 1d-f, 2c and 3a,b show N rising below the onset, peaking, and falling below 10 nV/K above the temperature where R vanishes (or with R never vanishing). The pattern holds across R_N from 0.5 to 21 kOhm and fields to 9 T. The threshold is a detection level, not a transition; it is stated as such (p.6).

**Literature.** An abrupt disappearance of the Nernst signal across a gate-tuned transition in monolayer WTe2 has been reported [C-009], and vortex Nernst signals generally shrink toward low T [C-004].

**Alternatives.** Instrumental: a second method and device (Fig. S3g) argue against it. Physical alternatives bear on the interpretation (D-05, D-06), not on the observation.

**Standard practice.** P-1, P-3.

**Strongest reading.** On cooling, N drops below about 10 nV/K while the sheet resistance is still finite.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d-f, 2c, 3a,b; C-009; C-004
- **Summary:** Seen in several samples and fields.

### C-02: Persists to lowest temperature

**Claim (verbatim).** "this Nernst collapsed resistive states persists down to the lowest measurable temperature." (p.4; Fig. 1e,f)

**Internal evidence.** Resistance data reach 2 K (Figs. 1e,f, S2). The Nernst points shown stop between 10 and 20 K (Figs. 1e,f, S3g). The maps of Figs. 3b and S7 extend to 0 K without showing where data exist.

**Literature.** None needed.

**Alternatives.** A signal reappearing below 10 K, where the resistance saturates (the anomalous-metal plateau), is not tested by any plotted point.

**Standard practice.** Data points shown for the range claimed (P-1).

**Strongest reading.** N stays below the floor down to about 10 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1e,f, S3g
- **Would settle it:** N(B) traces at 2-10 K.
- **Summary:** Plotted Nernst data stop near 10 K; plateau regime not shown.

### C-03: SC sample: 20 K window

**Claim (verbatim).** "the Nernst signal drops below the experimental resolution (10 nV/K) at 𝑇𝑇N0 , approximately 20 K above 𝑇𝑇c0,𝐵𝐵=3T" (p.4; Fig. 1d)

**Internal evidence.** Read from Fig. 1d enlarged: the T_c0 marker is at 15 +/- 1 K and the T_N0 marker at 45 +/- 1 K, a difference of 30 K.

**Literature.** None needed.

**Alternatives.** A different T_c0 definition; the figure marks only one.

**Standard practice.** P-9.

**Strongest reading.** T_N0 exceeds T_c0(3 T) by about 30 K in this sample.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** Correct the number.
- **Summary:** Fig. 1d gives 30 K.

### C-04: AM sample collapses at 25 K

**Claim (verbatim).** "𝑁𝑁(𝐵𝐵) ultimately falls below 10 nV/K across the full field range (|𝐵𝐵| ≤ 9 T) at approximately 25 K." (p.5; Fig. 2c,g)

**Internal evidence.** The lowest trace of Fig. 2c (25 K) stays within about 10 nV/K of zero to 9 T, and the 9 T end of the dashed contour in Fig. 2g sits near 26 K. Fig. S4a disagrees (30 K), treated under A-08.

**Literature.** None needed.

**Alternatives.** None material.

**Standard practice.** P-9.

**Strongest reading.** At 25 K, N is below 10 nV/K at all fields in sample AM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2g
- **Summary:** Figs. 2c and 2g agree; S4a differs (A-08).

### C-05: Field profile evolves from tilted hill

**Claim (verbatim).** "gradually evolves from a 'tilted hill' field profile—characteristic of mobile Abrikosov vortices24, 25 and fluctuating Cooper pairs17, 26—to an approximately linear field dependence." (p.5; Fig. 2c)

**Internal evidence.** Fig. 2c enlarged: the trace near 75 K rises, peaks near 6-7 T (about 0.15 uV/K) and falls to about 0.135 at 9 T, and the near-zero trace around 80 K also turns over. Traces from about 65 K down to 30 K are close to straight lines to 9 T.

**Literature.** A field profile that rises, peaks and falls is the usual shape of vortex and fluctuation signals [C-004].

**Alternatives.** At 80 K the negative normal-state background may contribute to the turnover.

**Standard practice.** P-9.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-004
- **Would settle it:** Nothing further needed.
- **Summary:** Peaked profile near 75 K, linear at lower temperature.

### C-06: Negative signal from holes

**Claim (verbatim).** "Above 𝑇𝑇conset , hole carriers produce a negative Nernst signal." (p.5; Fig. 2c)

**Internal evidence.** The negative sign at 85-90 K is shown. That holes are its cause is asserted.

**Literature.** The review cited as ref. 15 gives the quasiparticle Nernst magnitude from mobility over Fermi energy and does not tie its sign to the carrier charge [C-004].

**Alternatives.** Under reversal of the carrier charge, the Seebeck coefficient and Hall angle change sign, while N = (alpha_xy sigma_xx - alpha_xx sigma_xy)/|sigma|^2 does not (alpha_xx and sigma_xy are both odd). The sign is set by the energy dependence of scattering and by sign convention, not by electrons versus holes. Substrate, contact or electrode contributions are a further possibility.

**Standard practice.** P-13.

**Strongest reading.** The normal-state Nernst signal of sample AM is small and negative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-004
- **Would settle it:** A band or scattering model giving the sign, or a reference electron-doped film.
- **Summary:** Nernst sign does not follow the carrier sign.

### C-07: R_N suppresses Nernst magnitude

**Check.** Figs. 3b and S7 show the peak N falling from about 0.6 uV/K at low R_N to a much paler signal at 15-20 kOhm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Supp. Fig. S7
- **Summary:** Visible in the maps.

### C-08: R_N suppresses temperature range

**Claim (verbatim).** "Increasing 𝑅𝑅N suppresses both the magnitude and temperature range of the finite Nernst response." (p.7; Fig. 3b)

**Internal evidence.** Read from the boundaries of Fig. 3b (9 T), +/-3 K: at R_N about 0.5 kOhm the finite-N window runs from about 55 to 87 K (width about 32 K); at 20 kOhm from about 21 to 77 K (width about 56 K). Fig. S7a shows the same falling lower boundary. The range grows with R_N. (This judges only the temperature-range half of the sentence.)

**Literature.** None needed.

**Alternatives.** Field range rather than temperature range was meant; the sentence says temperature.

**Standard practice.** P-9.

**Strongest reading.** Increasing R_N lowers N and moves T_N0 to lower temperature, widening the window in which N is detectable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Supp. Fig. S7a
- **Would settle it:** Correct the sentence.
- **Summary:** Fig. 3b shows the window widening.

### C-09: Ground-state boundaries weakly field dependent

**Claim (verbatim).** "notably, the boundaries separating these states are only weakly field dependent (Supplementary Fig. S7)." (p.7)

**Internal evidence.** The states referred to are superconductor, anomalous metal and insulator, which are defined by R(T). Fig. S7 plots only the Nernst signal at 9, 6, 3 and 1 T, with dashed contours only in panel a. It shows no SC/AM/INS boundary.

**Literature.** None needed.

**Alternatives.** The sentence may mean the Nernst boundary; Fig. S7 draws it at one field only, and Fig. 2g shows the 10 nV/K contour moving strongly below about 2 T.

**Standard practice.** P-9.

**Strongest reading.** At 9 T the figure gives one set of boundaries; their field dependence is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Fig. S7; Fig. 2g
- **Would settle it:** R/R_N maps at several fields.
- **Summary:** Cited figure does not show these boundaries.

### C-10: T_N0 below T_osc

**Check.** Fig. 3c puts T_osc between about 70 and 45 K, above the Fig. 3b T_N0 line (about 40 to 21 K) for R_N above about 2 kOhm. The oscillation traces are shown only for sample AM (Fig. S2d), so the other diamonds rest on data not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; Supp. Fig. S2d
- **Summary:** Holds in the plotted values.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: C-07 and C-08 split from one sentence
