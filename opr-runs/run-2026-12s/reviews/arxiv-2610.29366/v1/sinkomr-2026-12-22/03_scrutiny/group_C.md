# Group C: Specific heat and thermal transport

### C-01: specific-heat parameters

**Claim (verbatim).** "fitting the low-temperature specific heat to Cp = γT + βC T3 gives γ = 90 mJ mol−1 K−2 and a Debye temperature ΘD = 185 K" (p.4, Fig. 2(b))

**Internal evidence.** The inset is linear with intercept about 0.09 J/mol K^2 and slope about 3.9e-3 J/mol K^4, giving Theta_D = 186 K for 13 atoms; vs recomputes to 1782 m/s.

**Literature.** Ref. 26 reports gamma = 75 mJ/mol K^2 for its crystals [C-001].

**Alternatives.** Magnetic or Kondo contributions above 2 K may enter the extrapolation.

**Standard practice.** No fit uncertainty (P-3).

**Strongest reading.** The claim as written for this specimen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** The linear C/T plot supports both values; no uncertainty is given and gamma differs from Ref. 26's 75.

### C-02: thermal conductivity is mostly phononic

**Check.** At 80 K the plotted electronic part is 1.4 of 15.9 W/mK; Wiedemann-Franz with Fig. 1(c) gives only 0.39, so phonon dominance holds either way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Summary:** Phonons dominate under either resistivity curve.

### C-03: electronic term from Wiedemann-Franz

**Claim (verbatim).** "The electronic part is estimated from the Wiedemann–Franz law, κel = L0 T σxx" (p.5, Fig. 2(c))

**Internal evidence.** At 80 K: L0 T/rho = 2.44e-8 x 80 / 5.03e-6 = 0.39 W/mK, plotted 1.40. At 50 K: 0.22 against 0.75. At 30 K: 0.102 against 0.33. These ratios (3.6, 3.45, 3.2) equal the mobility discrepancy at the same temperatures (A-10), so both used a resistivity other than the plotted one.

**Literature.** Wiedemann-Franz law.

**Alternatives.** A second specimen measured for thermal transport would explain it; none is stated. A Lorenz number 3.5 times L0 is not what the text says was used.

**Standard practice.** P-14, P-22: departs.

**Strongest reading.** kappa_el is small; at 80 K the phonon part would be 15.5 rather than 14.5 W/mK, which changes no conclusion about kappa.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 2(c)
- **Would settle it:** Recompute kappa_el from the resistivity of the specimen used for kappa.
- **Summary:** The plotted kappa_el is 3.2–3.6 times what the law gives with the Fig. 1(c) resistivity.

### C-04: glass-like phonon conductivity

**Check.** kappa_ph rises from 1.5 W/mK at 2 K to 12.9 at 30 K and 14.5 at 80 K. The further suggestion of spin-phonon coupling is worded as a possibility and is not tested here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Summary:** kappa_ph rises monotonically to 80 K with no peak.

### C-05: phonon mean free path

**Claim (verbatim).** "The resulting ℓph and ℓph/(µT) evolve smoothly through 20–25 K" (p.5, Fig. 2(d))

**Internal evidence.** l = 3 kappa_ph/(C_ph vs) with C_ph = (Cp - gamma T)/(V N_A): 10 K gives 0.59 um (plotted 1.35), 30 K 0.073 (0.169), 80 K 0.024 (0.055): ratio 2.3 throughout. l_ph/(mu T) also inherits the mobility of A-10, and its axis unit is inconsistent with the plotted numbers.

**Literature.** Kinetic formula.

**Alternatives.** A different volume normalisation would give a constant factor; none is stated.

**Standard practice.** P-4, P-14: departs.

**Strongest reading.** A smooth temperature dependence through 20–25 K; absolute values about 2.3 times smaller than plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b,c,d)
- **Would settle it:** Give the volume and heat capacity used and recompute l_ph.
- **Summary:** The curves are smooth, but l_ph is 2.3 times the stated formula evaluated with the paper's own data.

### C-06: lambda-like anomaly

**Claim (verbatim).** "a lambda-like anomaly appears in the specific heat at TF" (p.7, Fig. 2(b))

**Internal evidence.** Fig. 2(b) shows a peak of several J/mol K centred near 69.5 K.

**Literature.** Ref. 26 reports a subtle kink at 72 K and the absence of a lambda-type anomaly [C-001]. The paper does not mention this difference.

**Alternatives.** Sample difference; addenda or grease effects, which the paper does not discuss.

**Standard practice.** P-12, P-13.

**Strongest reading.** The anomaly is present in these data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); C-001
- **Summary:** A small peak near 70 K is visible; Ref. 26, unlike this paper, reports no lambda-type anomaly.

### C-07: anomaly as short-range order

**Claim (verbatim).** "Similar specific-heat anomalies without conventional long-range magnetic order have been reported in frustrated magnets, such as γ-BaCo2(PO4)2 and Yb2Ti2O7 [67, 68]." (p.7)

**Internal evidence.** Used to support the reading of C-06.

**Literature.** Abstracts: BaCo2(PO4)2 shows a broad peak with weak kinks at about 6 and 3.5 K [C-011]; Yb2Ti2O7 has a lambda transition near 0.24 K without long-range order [C-012].

**Alternatives.** Not applicable.

**Standard practice.** P-15.

**Strongest reading.** Specific-heat features without long-range order occur in frustrated magnets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; C-012
- **Would settle it:** Cite a case with a lambda-like peak and only short-range order, or say the shapes differ.
- **Summary:** Yb2Ti2O7 has a lambda transition without long-range order; BaCo2(PO4)2 shows a broad peak with two weak kinks, not a lambda peak.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
