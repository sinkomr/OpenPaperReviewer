# Phase 3: Group A, samples and band gaps

### A-01: XRD and crystal quality

**Check.** One (00l) reflection per crystal (Fig. 1c), measured off a face. It shows c-axis order and a single layer spacing each; several peaks have shoulders, and no rocking curve or widths are given. It does not measure point-defect density, which the PL discussion turns on.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** Rocking-curve width and a multi-reflection refinement.
- **Summary:** Shows layer ordering, not overall crystal quality.

### A-02: Stoichiometry

**Check.** EDS is stated to give stoichiometric compositions "within error", but no composition or error is given. EDS error of order a few atomic percent would not resolve the vacancy levels discussed on p. 4.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** A table of measured atomic fractions with uncertainties.
- **Summary:** No EDS values are reported.

### A-03: Band-gap values

**Claim (verbatim).** "We estimated the bandgaps of the four materials … All four MCPs exhibit … band gaps ranging from 2.6 – 2.8 eV, consistent with previously reported values" (p. 4, Fig. 1d)

**Internal evidence.** Fig. 1d tangents reach zero at 2.76 (CuInP2S6), 2.62 (AgInP2S6), 2.70 (CuScP2S6) and 2.63 eV (AgScP2S6), read ±0.02. Only AgInP2S6 has a clean edge. For the other three, [F(R)hv]^2 does not return to zero below the gap: it stays at 25-65% of the value reached far above the edge, and the tangent is drawn up to 1.4 eV above the intercept (CuInP2S6, fit region about 3.6-4.0 eV). The dashed gap line in Fig. 2a sits at 2.82 eV, 60 meV from the Fig. 1d intercept. No fit ranges or uncertainties are given.

**Literature.** The paper says these agree with refs. 22-25. The DFT work of ref. 25 computes 2.23 and 2.42 eV for CuScP2S6 and AgScP2S6 [C-006], values a semilocal-type calculation would be expected to place below experiment; ref. 32 as a preprint reports 2.74 eV for AgScP2S6 from absorption [C-002]. Refs. 22 and 24 could not be read beyond their abstracts, which give no gap.

**Alternatives.** Kubelka-Munk theory relates diffuse reflectance of an optically thick scattering layer to K/S. The data here are micro-reflectance through a 74x objective from flat crystals on silicon, where specular reflection and interference or substrate transmission can shape R. Nothing in the paper excludes this.

**Standard practice.** P-19, P-3. A gap would normally come from transmission or ellipsometry on single crystals, or diffuse reflectance on powder, with the fit window and uncertainty stated.

**Defence.** The paper offers the values as estimates and as a range consistent with earlier work (p. 4), and the excitation choice (p. 4) needs only gaps well below 5 eV. Opened preprints give about 2.9 eV for CuInP2S6 [C-004] and 2.74 eV for AgScP2S6 [C-002], near the range. The uncertainty calls for stated error bars; the band-edge assignment that leans on these values is judged under B-05.

**Strongest reading.** The edges of the four compounds lie roughly in the 2.6-2.8 eV region; the individual values are uncertain by more than the differences among them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2a; C-006; C-002; C-004
- **Would settle it:** Transmission or ellipsometry on thin flakes, or diffuse reflectance on powders, with stated fit ranges.
- **Summary:** Kubelka-Munk and long extrapolations on non-ideal data give gaps with large, unstated uncertainty.

### A-04: Direct gaps

**Claim (verbatim).** "All four MCPs exhibit direct band gaps" (p. 4)

**Internal evidence.** Only Tauc plots with exponent 2 are shown. No indirect-gap plot is compared, and for three samples the plot is not linear enough to prefer either form (see A-03).

**Literature.** The DFT study the paper cites as ref. 27 finds AgInP2S6 an indirect-gap semiconductor [C-005].

**Alternatives.** A squared plot with a linear stretch arises for many edges; an indirect edge with strong Urbach tail or an artefact of specular reflectance would do the same.

**Standard practice.** P-19. Directness is normally argued from both Tauc forms, temperature-dependent absorption, or band-structure calculation.

**Strongest reading.** The data do not decide direct against indirect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-005
- **Would settle it:** Absorption coefficient spectra analysed for both forms, with a band-structure comparison.
- **Summary:** A Tauc plot drawn in one form cannot establish a direct gap.

### A-05: In4/3P2S6 listed as bimetallic

**Check.** In4/3P2S6 contains one metal, indium (its cations and vacancies are ordered) [C-012]. It is not a bimetallic MCP.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 2; C-012
- **Would settle it:** Remove it from the list.
- **Summary:** The formula has only one metal.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
