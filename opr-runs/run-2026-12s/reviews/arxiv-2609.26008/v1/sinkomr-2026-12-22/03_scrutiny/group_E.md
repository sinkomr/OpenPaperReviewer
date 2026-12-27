# Group E: Impedance

### E-01: Nyquist shape

**Check.** Fig. 8a,b show no resolved arc and a nearly straight branch at about 58–67° from the real axis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8, p. 17
- **Summary:** No semicircle is resolved and the low-frequency branch is nearly straight.

### E-02: impedance FeHCF to NiHCF

**Claim (verbatim).** "the impedance increasing by more than one order of magnitude from FeHCF to NiHCF" (Abstract)

**Internal evidence.** Lowest-frequency points read from Fig. 8 (Ω): FeHCF 267 − j600, |Z| = 657; CoHCF 3620 − j5800, |Z| = 6840; NiHCF 4010 − j9380, |Z| = 10200. NiHCF/FeHCF = 15.5 in |Z| and 15 in Z′. Reading error about 3%.

**Literature.** None needed.

**Alternatives.** The difference could reflect different electroactive loading, cracking or DC bias; this claim does not assert a cause.

**Standard practice.** One film per composition and no replicate (P-16).

**Strongest reading.** For these three films the low-frequency impedance differs by a factor of about 15.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8, p. 17
- **Summary:** At the lowest frequency |Z| is about 0.66 kΩ for FeHCF and 10.2 kΩ for NiHCF.

### E-03: the NiHCF Z′ value

**Check.** Fig. 8a: NiHCF lowest-frequency point Z′ ≈ 4010 Ω, −Z″ ≈ 9380 Ω. The real-part ratio to FeHCF (267 Ω) is 15, or 1.2 orders, not 1.5. CoHCF (3620 Ω) and NiHCF real parts differ by only 11%. The ordering and claim E-02 survive.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a, p. 17; paper: Table 5, p. 10
- **Would settle it:** Correct Table 5.
- **Summary:** NiHCF Z′ at the lowest frequency is about 4.0 kΩ, not 9.0 kΩ; 9 kΩ matches −Z″.

### E-04: fit quality

**Claim (verbatim).** "The fitted spectra reproduce the experimental response with relative fitting errors below 10%" (§3.5, p. 10)

**Internal evidence.** Fig. 8a: at Z′ ≈ 4000 Ω the NiHCF fit gives −Z″ ≈ 7100 Ω against 9380 measured (−24%; even the perpendicular distance from that point to the fit line is about 12% of |Z|); at Z′ ≈ 3450 Ω the CoHCF fit gives ≈ 6500 against ≈ 5500 (+18%). Table 6 in Rs + (R∥CPE) + W at 0.1 Hz (ω = 0.628 s⁻¹; W as a Warburg coefficient in Ω s^-1/2, as labelled, W/√ω·(1−j)): FeHCF 141 − j15 against 267 − j600; CoHCF 3540 − j1390 against 3620 − j5800; NiHCF 1650 − j1490 against 4010 − j9380. Reading W as an admittance, or placing it in series with R, still leaves NiHCF off by a factor of about 4 or more in −Z″; only FeHCF comes close in one of these variants. With W read as labelled, its term is negligible and −Z″ is low by factors of about 40 (Fe), 4 (Co) and 6 (Ni). The dashed line ('Fit (FeHCF)' in the legend, a 45° guide in the caption) is not counted as a fit.

**Literature.** A circuit is not unique, and data validity should be checked before fitting [C-001].

**Alternatives.** The "below 10%" may be an average over all points, most of which lie at low impedance; the paper does not define it. A different circuit or definition of Q or W from the one written would change the Table 6 check; none is stated.

**Standard practice.** Fits need residuals, parameter errors and a validity test (P-2, P-19).

**Strongest reading.** The fitted lines follow the low-impedance points roughly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a,b, p. 17; paper: Table 6, p. 10
- **Would settle it:** The fit files: circuit definition, units, residuals and a plot of each model over its data.
- **Summary:** Plotted CoHCF and NiHCF fits miss −Z″ by about 20–25% at large impedance, and Table 6 values do not regenerate the spectra.

### E-05: fitted resistance

**Claim (verbatim).** "the transport resistance increases by almost two orders of magnitude from FeHCF to NiHCF" (§3.5, p. 10)

**Internal evidence.** 8.9e3/1.3e2 = 68, so the arithmetic matches Table 6. But the spectra show no arc or turnover, so a resistance of several kΩ in parallel with a CPE is weakly constrained, no errors are given, and the values do not regenerate Fig. 8 (E-04).

**Literature.** [C-001] on non-uniqueness of circuits.

**Alternatives.** The difference in R may be a fitting artefact.

**Standard practice.** Needs parameter uncertainties (P-3, P-19).

**Strongest reading.** Low-frequency impedance rises about 15-fold (Fig. 8, E-02). The abstract and §4 rest on impedance, not on the fitted R, so they stand without this number.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Table 6, p. 10; paper: Fig. 8, p. 17
- **Would settle it:** A converged fit with parameter errors, ideally with data to lower frequency.
- **Summary:** R comes from a fit that does not reproduce the spectra, and no arc constrains it.

### E-06: the CPE exponent

**Claim (verbatim).** "The constant phase element exponent decreases systematically from n = 0.80 for FeHCF to n = 0.60 for NiHCF" (§3.5, p. 10)

**Internal evidence.** In Rs + (R∥CPE) + W, the parallel element has a phase between 0 and −90n degrees and the Warburg term −45°. A sum of such terms cannot exceed max(90n, 45) degrees after Rs is removed: 54° for n = 0.60. Fig. 8 gives atan(9380/(4010−18)) = 67° for NiHCF at the lowest frequency; FeHCF is also 67° and CoHCF 58°. The same bound holds if W is in series with R inside the parallel branch. So the data do not show NiHCF as less capacitive than FeHCF.

**Literature.** Depression of the exponent has several origins [C-004, C-005].

**Alternatives.** A different circuit, or another definition of n.

**Standard practice.** Parameter errors and a model that fits (P-19).

**Strongest reading.** Phase angles at 0.1 Hz are 67°, 58°, 67°: no monotonic trend.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, p. 17; paper: Table 6, p. 10
- **Would settle it:** Refit with residuals shown; report the local phase angle against frequency (Bode plot).
- **Summary:** n = 0.60 allows a phase of at most 54°, but the NiHCF data reach about 67°.

### E-07: no semi-infinite diffusion

**Check.** The branch lies at about 58–67°, so semi-infinite diffusion alone does not describe the measured window. Finite, blocked diffusion in a thin film does the same and is not excluded. The 45° guide described in the Fig. 8 caption is not at 45° in data units (slope about 3) and is labelled a fit in the legend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, p. 17
- **Summary:** The measured branch is steeper than 45°.

### E-08: coupled transport

**Claim (verbatim).** "Electrochemical impedance spectroscopy reveals that charge storage is governed by coupled ion-electron transport processes" (Abstract)

**Internal evidence.** The spectra show distributed, non-ideal behaviour. EIS of one DC potential cannot by itself separate ionic from electronic transport.

**Literature.** Hexacyanoferrates reversibly intercalate alkali and ammonium ions as battery electrodes [C-013, abstract].

**Alternatives.** A porous or rough electrode alone gives similar spectra.

**Standard practice.** Separating the two would need a mass-sensitive or blocking-electrode method.

**Strongest reading.** Read with the literature, charge storage involves coupled ion and electron transport.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §1, p. 1; C-013
- **Summary:** Coupled ion and electron transfer in PBA redox is established; the spectra are compatible with it but do not show it by themselves.

## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
