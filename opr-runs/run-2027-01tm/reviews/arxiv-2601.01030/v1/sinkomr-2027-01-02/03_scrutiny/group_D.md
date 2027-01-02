# Phase 3: Group D, Thickness dependence and dynamics

### D-01: Saturation with thickness

**Claim (verbatim).** "The amplitude increases up to 𝑑 = 30 QL, but, importantly, saturates at larger thicknesses." (p. 4; Fig. 3b)

**Internal evidence.** Values: 1.0, 1.55, 2.15, 2.4, 2.15 (±0.4, ×1e-7) at 10, 16, 30, 32, 50 QL. Only one point lies beyond 32 QL.

**Literature.** Not needed.

**Alternatives.** Absorption and THz outcoupling both depend on d and can flatten a series (see E-14).

**Standard practice.** Meaning of the error bars and the SIA extraction (Supplemental IV) not available.

**Strongest reading.** As written for the measured signal, with one point beyond 32 QL.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Points rise from 10 to 30 QL and are level within error bars to 50 QL.

### D-02: Dynamics slow with thickness

**Claim (verbatim).** "as 𝑑 increases from 10 QL to 30 QL and 50 QL, the rise and decay of 𝐽x−(𝑡) slow down significantly" (p. 4; Fig. 3c)

**Internal evidence.** Peaks at about 0.12, 0.17 and 0.26 ps; half-maximum decay at about 0.25, 0.5 and 1.0 ps.

**Literature.** Not needed.

**Alternatives.** Thickness-dependent deconvolution errors are unlikely to give a fourfold change.

**Standard practice.** The extraction follows Ref. [29]; response function not shown.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Peak position and decay both lengthen clearly with d.

### D-03: Relaxation time linear in d

**Claim (verbatim).** "The relaxation time of the magneto-photocurrent 𝐽x− increases linearly with the TI thickness 𝑑" (p. 5; Fig. 3c inset)

**Internal evidence.** τ = 0.10, 0.30, 0.50 ps at 10, 30, 50 QL, exactly on 10 fs/nm. Fits use two time constants plus amplitude.

**Literature.** Not needed.

**Alternatives.** Any drift across the film at a thickness-independent velocity, including a uniform field, also gives τ ∝ d, so linearity does not identify the field profile.

**Standard practice.** P-2.

**Strongest reading.** The decay time increases with d, approximately linearly over three thicknesses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Fit uncertainties and more thicknesses (16 and 32 QL exist).
- **Summary:** Three fitted values lie on a line, with no uncertainties and a visibly imperfect fit at 50 QL.

### D-04: Excellent fits

**Check.** At 50 QL the data lie above the fit from about 0.4 to 1.2 ps and below it from about 1.5 to 1.9 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Residuals with noise level.
- **Summary:** Fits are good at 10 and 30 QL and show systematic residuals at 50 QL.

### D-05: τ_TSS agrees with conductance

**Claim (verbatim).** "The extracted 𝜏TSS ≈ 100 fs agrees with values inferred from previous THz-conductance measurements [24,40]." (p. 5)

**Internal evidence.** The fitted τ_TSS is not listed per thickness. A two-exponential convolution is symmetric in its time constants, and at 10 QL τ_TSS = τ_jz.

**Literature.** Aguilar et al. report a Drude width of about 1.2 THz [C-008], τ = 1/(2π × 1.2 THz) ≈ 0.13 ps.

**Alternatives.** The 100 fs rise may include instrument response or carrier thermalization.

**Standard practice.** Uncertainty on τ_TSS missing.

**Strongest reading.** As written, at order-of-magnitude level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-005
- **Summary:** THz conductance scattering rates on similar films correspond to about 0.1 ps.

### D-06: N_SC from slope

**Check.** N = ε ε0/(e μ τ/d). With assumed ε = 100 and μ = eτ_b/m* = 0.046 m²/Vs (τ_b = 37 fs, m* = 0.14 m0): 8.85e-10/(1.6e-19 × 0.046 × 1.0e-5) = 1.2e16 m^-2 = 1.2e12 cm^-2. The result scales as 1/μ and ε.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2)
- **Would settle it:** State ε_DC, μ_e and their uncertainties.
- **Summary:** The order of magnitude follows from Eq. (2) with typical inputs; the inputs and uncertainty are not given in the main text.

### D-07: Agreement with STM vacancy density

**Claim (verbatim).** "This estimation is consistent with the Selenium vacancy density of ∼ 10¹² cm−2 obtained by scanning tunneling microscopy [27]." (p. 5)

**Internal evidence.** The paper states its films are grown on Al2O3 and names no buffer layer.

**Literature.** Koirala et al. (arXiv v1) [C-002]: n_sheet ≈ 1–3e12 cm^-2 for films on an In-based buffer layer, ≲5e12 total, and about 40e12 cm^-2 for films grown on Al2O3, both from Hall effect; STM is used to count In antisite defects and identify Se vacancies, with no vacancy density given. Bansal et al. find about 3e13 cm^-2 for one channel on Al2O3 [C-001].

**Alternatives.** The authors may have used buffered films, or the published version of Ref. [27] may add an STM density; neither is stated.

**Standard practice.** P-9.

**Strongest reading.** The inferred N_SC resembles the carrier density of buffer-layer films of Ref. [27], not that of films grown directly on Al2O3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-001
- **Would settle it:** A vacancy or ionized-donor sheet density measured on films grown like the ones used.
- **Summary:** Ref. [27] reports no such STM vacancy density, and gives about 4e13 cm^-2 sheet carriers for films grown directly on Al2O3.

### D-08: Space-charge field from positive vacancies

**Claim (verbatim).** "It arises from positively charged Selenium vacancies at the Bi2Se3 interface and can be reasonably well modeled by 𝐸SC(𝑧) = −𝑍0𝑐𝑒𝑛0𝑧/𝜀DC" (p. 5; Fig. 4b)

**Internal evidence.** By Gauss's law, E = −e n0 z/(ε ε0) with E(0) = 0 is the field of uniform negative charge. The text supplies positive Se vacancies "at the Bi2Se3 interface" and n0 = N_SC/d (p. 5). A positive sheet N_SC at z = d, compensated by uniform negative charge N_SC/d, gives exactly this profile and drives electrons to the surface. The text does not state the negative charge; the sheet alone would give a uniform field.

**Literature.** Refs. [37,38] (not opened) are cited for the model.

**Alternatives.** Other charge distributions (a narrow accumulation layer) give non-linear profiles. Fig. S10 was not seen.

**Standard practice.** P-10.

**Strongest reading.** A neutral film with a positive vacancy sheet at the surface and uniformly spread compensating electrons has the stated field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4b
- **Would settle it:** State the compensating charge and why it is uniform over 10–50 nm.
- **Summary:** The profile is consistent if uniform negative charge N_SC/d compensates a positive surface sheet; the text names only the positive vacancies.

### D-09: Drift time

**Check.** With v = z/τ, z(t) = z0 exp(t/τ), so arrival time is τ ln(d/z0). The exponential current at z = d follows from continuity with uniform initial density, as stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Wording change.
- **Summary:** τ_jz is the decay constant of the arriving current; the drift time from depth z is τ_jz ln(d/z).

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
