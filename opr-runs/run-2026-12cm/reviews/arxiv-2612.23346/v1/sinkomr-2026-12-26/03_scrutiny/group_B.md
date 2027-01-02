# Phase 3: Group B

### B-01: 4D-STEM fluence and dose

**Claim (verbatim).** "…delivered approximately 6.0 e−Å−2 pixel−1, corresponding to an absorbed dose of 21.6 MGy pixel−1 at 300 keV" (p. 2)

**Internal evidence.** 21.6/6.0 = 3.6 MGy per e⁻/Å², consistent with the dose axes of Fig. 3. Order check (recalled stopping power of about 2.4 MeV cm²/g for a hydrocarbon at 300 keV, not opened): 10¹⁶ cm⁻² × 2.4×10⁶ eV cm² g⁻¹ × 1.6×10⁻¹⁶ J g eV⁻¹ kg⁻¹ ≈ 3.8 MGy. The repository description gives 6.0 e⁻/Å², 15 nm probe, 3.2 nm step [C-001].

**Standard practice.** Probe current and its calibration are not stated (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 3
- **Summary:** Internally consistent and of the expected size; calibration not described.

### B-02: Perdeuteration reduces radiolytic damage

**Claim (verbatim).** "…we show that perdeuteration of the polycyclic aromatic hydrocarbon scaffold reduces the effects of radiolytic damage." (Abstract)

**Internal evidence.** Electron Bragg decay (Fig. 3e), X-ray Bragg decay (Fig. 5) and crater growth (Fig. 3f) all show the deuterated specimen changing more slowly, by factors of about 1.4 to 3. The diffraction differences are visible in the raw patterns (Figs. 3a,c, 5a–d). EELS agrees in direction but is harder to interpret (C-03, C-05).

**Literature.** Earlier H/D comparisons point the same way [C-005, C-006, C-010].

**Alternatives.** Crystal-to-crystal differences (thickness, orientation, mosaicity), purity of the two compounds, and session order (protiated first) are not controlled by any stated replicate (P-4, P-9). The same direction on two sample preparations and two facilities makes a chance difference of this size unlikely; a purity difference is not excluded.

**Standard practice.** Several crystals per isotopologue would be expected. Their absence leaves the factors uncertain more than the sign.

**Strongest reading.** For the p-terphenyl specimens studied at room temperature, the deuterated ones lost diffraction several-fold more slowly in electron and X-ray experiments.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; C-005
- **Summary:** Direction agrees across independent diffraction experiments; replication is not stated.

### B-03: Bragg critical-fluence ratio 2.6 ± 0.02

**Claim (verbatim).** "…was 2.6 ± 0.02× higher in p-terphenyl-d14" (p. 2)

**Internal evidence.** The paper defines critical fluence as that at which intensity falls to 1/e of its original value (p. 2, Table II). 865/327 = 2.645, and the fitted curves cross 1/e near 240 and 91 e⁻/Å². But (i) the protiated intensity stays at about 0.9–1.14 up to about 54 e⁻/Å² and its fit starts only there, while the deuterated fit starts at 6. The protiated crossing therefore includes a lag: the fitted decay constant is (91 − 54)/ln(1.09/0.368) ≈ 34 e⁻/Å², against (240 − 6)/ln(1/0.368) ≈ 234, a ratio near 7. The paper does not mention the lag or the fit windows. (ii) The deuterated points cross 1/e near 265, above the fit at 240, which gives about 2.9. That difference is more than ten times the quoted ±0.02.

**Alternatives.** The early protiated plateau may be reorientation of diffracting domains; if so it is a property of that crystal, not of the isotope.

**Standard practice.** Fit windows stated, the lag discussed, and spread over several crystals (P-2, P-10, P-11).

**Strongest reading.** By the paper's 1/e definition, the deuterated area shown reached the threshold at about 2.6–2.9 times the fluence of the protiated one. The ±0.02 describes at most a fit, and the factor is not a ratio of decay rates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Table II
- **Would settle it:** Critical fluences from several crystals per isotopologue, with the fit windows stated and the lag examined.
- **Summary:** One area each, with a protiated lag the paper does not discuss; ±0.02 is far smaller than the figure allows.

### B-04: Craters grow more slowly in d14

**Claim (verbatim).** "Perdeuteration suppresses the delocalization of electron beam-induced radiolytic damage." (Fig. 3 caption)

**Internal evidence.** At equal fluence the deuterated crater is smaller throughout Fig. 3f (diameter ratio about 1.4–1.7), and Fig. 3b,d show it.

**Alternatives.** Crater size depends on which reflections form the image (the cited group's preprint: higher-resolution reflections give larger craters [C-002]) and on thickness and orientation. The reflections' spacings are not given for either crystal (P-12). One crater each is shown.

**Strongest reading.** The deuterated crater shown grew more slowly than the protiated one.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d,f; C-002
- **Would settle it:** Several craters per isotopologue with matched reflection resolution.
- **Summary:** A clear difference in the craters shown; reflection choice and replication are not documented.

### B-05: Crater speed ratio 1.9 ± 0.1

**Claim (verbatim).** "…advanced 1.9 ± 0.1× more quickly in p-terphenyl than in p-terphenyl-d14" (p. 2)

**Internal evidence.** The crater follows a power law, so it has no single speed. From Fig. 3f the fitted-curve speed ratio, (b_H d_H)/(b_D d_D), runs from about 1.6 at 30 e⁻/Å² to about 2.1 at 200; the mean slope from 30 to 204 gives 1.32/0.72 ≈ 1.8; the diameter ratio is only 1.4–1.7. Table II's "nm per unit fluence" (1.3 and 0.70) has no stated definition.

**Strongest reading.** Over the common fluence range the protiated edge advanced roughly 1.6–2.1 times faster.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, Table II
- **Would settle it:** State how the rates were fitted and over what range.
- **Summary:** The ratio is fluence-dependent and its definition is not given.

### B-06: Power-law exponents

**Check.** The fitted curves in Fig. 3f follow the data and the stated exponents reproduce them (e.g. 318 nm × (60/204)^0.66 ≈ 142 nm). The ± values are presumably fit errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Exponents are consistent with the plotted fits.

### B-07: Dwell-point dose ratio

**Claim (verbatim).** "…three orders of magnitude higher than the corresponding dose at a standard probe position, where the dwell time is only 11 µs" (p. 2)

**Internal evidence.** 200 ms/11 µs = 1.8×10⁴, but each point is covered by about π(7.5 nm)²/(3.2 nm)² ≈ 17 probe positions per scan (step from [C-001]), so the ratio is about 1.1×10³. The paper should give the step size, without which this cannot be checked from its text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Holds once probe overlap (step size from the data record) is included.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
