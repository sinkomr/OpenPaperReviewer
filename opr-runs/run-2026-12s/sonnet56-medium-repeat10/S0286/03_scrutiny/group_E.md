# Phase 3: Group E, impedance spectroscopy

### E-01: Shape of the Nyquist plots

**Check.** Fig. 8 shows near-straight rising loci with no resolved semicircle for all three films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.5, p. 9
- **Summary:** Visible in Fig. 8.

### E-02: Impedance rises to 9.0 kΩ for NiHCF

**Claim (verbatim).** "The low-frequency real impedance increases from approximately 2.6 × 102 Ω for FeHCF to nearly 9.0 × 103 Ω for NiHCF" (§3.5, p. 9; Table 5)

**Internal evidence.** Fig. 8a: the lowest-frequency NiHCF point has Z′ ≈ 4.0 kΩ (±0.1) and −Z″ ≈ 9.4 kΩ. FeHCF (Z′ ≈ 0.27 kΩ) and CoHCF (≈ 3.6 kΩ) agree with Table 5; NiHCF does not. 9.0 kΩ is close to −Z″ or to the fitted R = 8.9 kΩ.

**Literature.** None.

**Alternatives.** The 0.1 Hz point could be off-scale, but the axis extends to 4.4 kΩ and the series ends at 4.0 kΩ.

**Standard practice.** —

**Strongest reading.** Z′ rises about 15-fold from FeHCF to NiHCF; NiHCF exceeds CoHCF by only about 10% in Z′ and about 50% in |Z|.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a, Table 5
- **Would settle it:** The tabulated impedance data.
- **Summary:** Fig. 8a puts NiHCF Z′ near 4 kΩ, not 9 kΩ; the more than tenfold rise from FeHCF still holds.

### E-03: More than tenfold increase from FeHCF to NiHCF

**Claim (verbatim).** "the impedance increasing by more than one order of magnitude from FeHCF to NiHCF" (Abstract, p. 1)

**Internal evidence.** From Fig. 8 at the lowest frequency: |Z| ≈ 0.66 kΩ (FeHCF) and ≈ 10.2 kΩ (NiHCF), ratio about 15; Z′ ratio also about 15. This stands even though Table 5 overstates NiHCF (E-02).

**Literature.** None.

**Alternatives.** Different thickness, cracking or area can change impedance; the claim is about the films as measured, not the cause.

**Standard practice.** Replicate films are not reported (P-13).

**Strongest reading.** For these three films the low-frequency impedance differs by more than a factor of ten.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract, p. 1
- **Summary:** Fig. 8 shows about a fifteenfold ratio for the films measured.

### E-04: Identical film thickness

**Claim (verbatim).** "Because all EIS measurements were performed using films of identical thickness" (§3.5, p. 9)

**Internal evidence.** No thickness of an EIS film is measured. §2.3 says both thin and thick films used 'the same electrodeposition protocol', stated as 50 mC, yet Table 3 gives 0.54–1.73 µm for that protocol, and even there thickness differs between metals (KCl: 1.57, 1.23, 1.25 µm). How ~200 nm films were made is not stated.

**Literature.** [41] reports 700 nm, about 1 µm and 300 nm for FeHCF, CoHCF, NiHCF at one charge (30 mC) [C-001].

**Alternatives.** Thickness differences alone change impedance and b.

**Standard practice.** Measured thickness per film.

**Strongest reading.** The EIS films were intended to be about 200 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §2.3, Table 3; C-001
- **Would settle it:** Deposition charge and measured thickness of each electrochemical film.
- **Summary:** Thickness was not measured, and the stated protocol gives micrometre films whose thickness differs by metal.

### E-05: Simple circuit adequate for compact films

**Claim (verbatim).** "the compact geometry of the present thin films (approximately 200 nm) is adequately described by this simpler model while minimizing parameter correlation" (§3.5, p. 9)

**Internal evidence.** The fit lines in Fig. 8a leave the data at high impedance (E-06). No image of the 200 nm films shows they are compact; thicker KCl NiHCF is cracked. No parameter correlations are given.

**Literature.** [78] treats CPE analysis; its choice of this circuit was not checked.

**Alternatives.** Porous or transmission-line response.

**Standard practice.** Kramers–Kronig test and residuals (P-16) [C-004].

**Strongest reading.** The circuit captures the qualitative shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Table 6
- **Would settle it:** Residual plots comparing this circuit with a transmission-line model.
- **Summary:** Adequacy and compactness are asserted; the fits visibly deviate.

### E-06: Fit errors below 10%

**Claim (verbatim).** "The fitted spectra reproduce the experimental response with relative fitting errors below 10%" (§3.5, p. 10)

**Internal evidence.** Fig. 8a: at Z′ ≈ 4.0 kΩ the NiHCF fit line is near −Z″ = 7.1 kΩ against data at 9.4 kΩ (−25%); at Z′ ≈ 3.5 kΩ the CoHCF line is about 6.5 kΩ against data near 5.5 kΩ (+18%). Separately, I evaluated the Table 6 circuit at 0.1 Hz. NiHCF: 1.65 − 1.49i kΩ with W as σ in Ω s^−1/2, at most about 2.5 − 2.4i kΩ for W as an admittance or inside the R branch, against 4.0 − 9.4i kΩ measured. CoHCF: at most about 5.3 − 3.2i against 3.6 − 5.8i kΩ. FeHCF: 0.14 − 0.015i with σ units, but 0.33 − 0.59i with W as an admittance inside the R branch, close to 0.27 − 0.60i measured.

**Literature.** Impedance fitting practice expects residuals and a consistency test [C-004].

**Alternatives.** Fig. 8 fit lines may be drawn from other parameters than Table 6; no reading of W that I tried reproduces the CoHCF or NiHCF data.

**Standard practice.** Residuals plot (P-16).

**Strongest reading.** The fits follow the data only at low impedance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a, Table 6
- **Would settle it:** Raw impedance data, the circuit topology and units, and residuals.
- **Summary:** Co and Ni fit lines miss the data by about 20%, and their tabulated parameters do not reproduce the plotted spectra.

### E-07: CPE exponent falls from 0.80 to 0.60

**Claim (verbatim).** "The constant phase element exponent decreases systematically from 𝑛 = 0.80 for FeHCF to 𝑛 = 0.60 for NiHCF" (§3.5, p. 10; Table 6)

**Internal evidence.** For CoHCF and NiHCF the parameters do not reproduce the spectra (E-06): with R = 8.9 kΩ and n = 0.60 the parallel element cannot give −Z″ of more than about R·tan(nπ/4)/2 ≈ 2.3 kΩ, against 9.4 kΩ measured. The lowest-frequency slopes in Fig. 8a give angles atan(−Z″/Z′) of about 66° (FeHCF), 58° (CoHCF) and 67° (NiHCF): NiHCF is not the most depressed. These angles are not n, but they show no monotonic Fe–Co–Ni trend. No uncertainties or replicates.

**Literature.** A CPE can arise from resistivity distributions normal to the film [C-003], so n is not a unique disorder measure; the paper says so.

**Alternatives.** Thickness, cracks, roughness, parameter correlation between n, Q, R and W.

**Standard practice.** Uncertainties, residuals and replicates (P-3, P-16).

**Strongest reading.** Table 6 lists three different n values; the data do not fix them.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 6, Fig. 8a
- **Would settle it:** A refit, with residuals and uncertainties, of published raw spectra from several films per composition.
- **Summary:** The n values come from a model that cannot reproduce the plotted spectra, and the raw curves show no monotonic trend.

### E-08: Solution resistance constant

**Check.** Tables 5 and 6 give 17.8–20.0 Ω and Fig. 8b intercepts are of that order, as expected for one electrolyte and cell. It rests on the high-frequency intercept, which does not depend on the disputed low-frequency fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.5, p. 10
- **Summary:** The intercepts agree with the tabulated values.

### E-09: Transport resistance rises almost 100-fold

**Claim (verbatim).** "the transport resistance increases by almost two orders of magnitude from FeHCF to NiHCF" (§3.5, p. 10)

**Internal evidence.** 8.9×10³/1.3×10² = 68. But R comes from a fit that does not reproduce the spectra (E-06), no semicircle is resolved, and so R is weakly constrained.

**Literature.** None.

**Alternatives.** Parameter correlation.

**Standard practice.** Uncertainty on R.

**Strongest reading.** Low-frequency impedance differs about 15-fold (E-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: Table 6, Fig. 8a
- **Would settle it:** R with confidence intervals from a model that fits.
- **Summary:** R is taken from a fit that does not describe the data.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07
- Registry changes made in this phase: none
