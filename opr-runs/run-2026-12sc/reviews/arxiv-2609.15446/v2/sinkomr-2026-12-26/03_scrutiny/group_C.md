# Group C: Calculations

### C-01: Allen-Dynes Tc agrees with experiment

**Claim (verbatim).** "We estimate a critical temperature of Tc = 1 K and 5.4 K for the 1T1H and 1T2H compounds, respectively. These values are in good agreement with the experiments" (p. 5-6)

**Internal evidence.** Against the samples studied: 1.0 vs 1.2 K (-17%) and 5.4 vs 4.1 K (+32%); against [11] values 1.23 and 5.7 K: -19% and -5% [C-002]. μ* = 0.15 is assumed. From the Allen-Dynes exponent with λ = 0.52 and 0.74, changing μ* from 0.10 to 0.20 changes Tc by a factor 2.3 to 0.28 (1T1H) and 1.5 to 0.57 (1T2H) relative to 0.15.

**Literature.** [30] supports a weak reduction of the Coulomb pseudopotential in NbSe2 but needed μ* = 0.28 to reproduce the bulk Tc with Eliashberg theory [C-011]; 0.28 here would nearly remove superconductivity in 1T1H.

**Authors' possible reply.** The studied 1T2H samples are disorder-suppressed (p. 4), and against the 5.7 K of [11] the 5.4 K is within 5%; μ* = 0.15 is stated openly (p. 5). The values do agree at that μ*. They are not a parameter-free test, because the cited support for a large μ* [30] does not fix 0.15.

**Alternatives.** Agreement by choice of μ*; spin fluctuations [C-005] and SOC are omitted.

**Standard practice.** Tc over a μ* range (P-12).

**Strongest reading.** With μ* = 0.15 the calculation gives the right order and ranking of Tc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II C, SI Fig. 1; C-011
- **Would settle it:** Tc(μ*) or an ab initio Coulomb treatment including spin fluctuations.
- **Summary:** Order and ranking agree for one assumed μ*, to which Tc is very sensitive.

### C-02: FET model captures the electron-phonon coupling

**Claim (verbatim).** "not only the electronic and vibrational properties [23, 26], but also the electron-phonon coupling of the misfit is fairly captured by the FET modeling." (p. 6)

**Internal evidence.** The only test is C-01, which depends on μ*. No comparison with a misfit supercell or a measured λ.

**Literature.** [23], [26] address electronic and vibrational properties, as the paper says; not opened (background).

**Alternatives.** Compensation between λ and μ*.

**Standard practice.** An independent λ (specific heat, ARPES kink) would test it.

**Strongest reading.** The model is consistent with the measured Tc scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C
- **Would settle it:** Comparison of λ with a measured mass enhancement.
- **Summary:** Consistency with Tc is weak evidence for the coupling itself.

### C-03: Γ gap lower than K gaps (calculated)

**Check.** Fig. 5: the Γ contour of 1T1H is at the low end (about 0.40 meV) and most K arcs near 0.50 meV, though some K segments are also low. In 1T2H the outer Γ contour has parts as high as the K contours. The difference is about 0.1 meV on averages of 0.45 and 0.91 meV. No pocket averages are given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Pocket-resolved gap histograms.
- **Summary:** Clear for 1T1H on average; mixed for the outer Γ sheet of 1T2H.

### C-04: ME average gaps imply Tc of 3 K and 6 K

**Check.** 0.45 meV/(1.764 kB) = 2.96 K and 0.91 meV/(1.764 kB) = 5.99 K. Arithmetic is right. It is a BCS weak-coupling estimate, not a solved Tc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II C
- **Summary:** Arithmetic checks as a BCS estimate.

### C-05: Factor 3 shows pronounced anisotropy

**Claim (verbatim).** "while the value for the 1T1H compound is three times larger, highlighting its pronounced anisotropic nature." (p. 6)

**Internal evidence.** The ratio 3 K/1 K is correct. But Fig. 5a spans only 0.40-0.50 meV (±11% about 0.45), too little to make anisotropic and isotropic Tc differ threefold.

**Alternatives.** A more likely cause (hypothesis) is that the two calculations treat μ* differently: the same 0.15 was used in Allen-Dynes and in Migdal-Eliashberg with a 384-frequency cutoff, and μ* depends on the cutoff. Using a BCS ratio and Matsubara-to-real continuation also contributes.

**Standard practice.** Compare isotropic and anisotropic Eliashberg solutions with identical μ* and cutoff (P-12).

**Severity check.** The conclusion (p. 7) rests Tc agreement on the Allen-Dynes values and the K-over-Γ ordering on Fig. 5, not on this factor, so correcting the sentence leaves the conclusions standing.

**Strongest reading.** The two methods disagree by a factor 3 for 1T1H.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C, Fig. 5a; SI
- **Would settle it:** Isotropic Migdal-Eliashberg run with the same settings.
- **Summary:** A ±11% gap spread cannot account for a threefold Tc difference between methods.

### C-06: λ/N(EF) nearly constant

**Check.** No N(EF) values are given; Fig. 2 is a rigid-band monolayer DOS, not the calculation. λ is 0.52 and 0.74 (ratio 1.42). The statement cannot be checked, and the "higher electron count" wording conflicts with the lower doping per Nb in 1T2H.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II C, SI Fig. 1
- **Would settle it:** N(EF) per Nb for both models.
- **Summary:** The ratio is asserted without its denominator.

### C-07: Quantitative agreement with calculated gaps

**Claim (verbatim).** "Comparison with anisotropic Migdal-Eliashberg calculations shows quantitative agreement with a momentum-resolved gap ∆(k)." (p. 2)

**Internal evidence.** Calculated: 0.40-0.50 meV (1T1H), 0.86-0.96 meV (1T2H). Measured: 1T2H edge about 0.62-0.67 meV, c-axis 0.25-0.3 meV; 1T1H edge about 0.2-0.3 meV, c-axis about 0.2 meV. Calculated/measured: 1T2H edge (K) about 1.4-1.5, c-axis (Γ, 0.86) about 3; 1T1H edge (0.50) about 1.7-2.5, c-axis (0.40) about 2. The calculated Γ/K contrast is about 0.8-0.9; the measured c/edge ratio for 1T2H about 0.4. The SI 1T2H doping (0.46 e) also differs from the measured 0.6.

**Literature.** Not needed.

**Authors' possible reply.** The studied 1T2H samples have a reduced Tc of 4.1 K (p. 4); a 5.7 K crystal would have a BCS gap of 0.86 meV, at the calculated value. This could narrow the 1T2H edge discrepancy, but not the 1T1H one (that Tc agrees with earlier work, p. 4, and the gaps still differ by about a factor of 2), nor the contrast between geometries. The conclusion (p. 7) claims only the K-over-Γ ordering, which is judged as C-08.

**Alternatives.** Overestimated gaps from μ*, missing spin fluctuations [C-005].

**Standard practice.** Simulated dI/dV from Δ(k) overlaid on data (P-6).

**Strongest reading.** Calculation and experiment agree that the Γ gap does not exceed the K gap. That qualitative ordering is a different claim (C-08); what is asserted here is quantitative agreement, which does not hold in any form, so the headline rule gives Critical.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 5, Sec. II C
- **Would settle it:** Simulated spectra from the calculated Δ(k) on the measured data.
- **Summary:** Calculated gaps exceed measured ones by factors of about 1.4 to 3 and miss the contrast between geometries.

### C-08: Stronger pairing on K in accordance with observation

**Check.** Qualitative ordering in Fig. 5 agrees with the paper's reading of the spectra, but the calculated contrast is about 10-20% against a factor of about 2.5 (1T2H) in the data, and the pocket assignment of the data is open (B-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** As for C-07 and B-08.
- **Summary:** Same sign of difference, very different size, assignment unproven.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
