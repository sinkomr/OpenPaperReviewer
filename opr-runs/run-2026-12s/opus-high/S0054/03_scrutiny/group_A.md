# Group A: Sample, methods and imported background

Passages re-read: pp. 2–4; Fig. 2. Digitized values come from `00_extraction.md` §3.

### A-01: Layers are amorphous

**Claim (verbatim).** "The layers were deposited at room temperature to minimize thermally activated lithium diffusion during growth, ensuring the formation of an amorphous thin multilayer." (p. 3)

**Internal evidence.** No diffraction, electron microscopy or spectroscopy is shown or cited for this stack. Room-temperature sputtering makes an amorphous film likely, but "ensuring" is asserted. The abstract and conclusion carry the word ("buried amorphous LiCoO2/…", p. 2; "buried amorphous LCO/LAGP interface", p. 8), and the interpretation on p. 7 (E-06) uses it.

**Literature.** None cited for the structural state.

**Alternatives.** Nanocrystalline LCO or partially crystallized LAGP after deposition on a ceramic substrate; nothing in the paper excludes them.

**Standard practice.** A structural check (XRD or electron diffraction) is the ordinary demonstration (P-30).

**Strongest reading.** The layers were sputtered at room temperature, which commonly gives amorphous or poorly crystalline films; their structure was not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, no structural data
- **Would settle it:** XRD or electron diffraction of a companion film from the same deposition.
- **Summary:** Amorphous state is asserted from deposition temperature; no structural measurement is shown.

### A-02: Stack thickness ≈ 450 nm

**Check.** Not measured in a way the paper shows, but Fig. 2 places the lower Cu peak at ≈ 4100 × 10^15 at./cm²; 4100 × 10^15 cm−2 / 450 × 10^−7 cm = 9.1 × 10^22 at./cm³, a normal atomic density for oxide films (LiCoO2 bulk ≈ 1.2 × 10^23 at./cm³ from ρ = 5.05 g/cm³, M = 97.9 g/mol, 4 atoms per formula unit). Consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 450 nm is consistent with Fig. 2's ~4100 × 10^15 at./cm² at a normal oxide density.

### A-03: NDP total Li 2.21 × 10^16 cm−2

**Claim (verbatim).** "The NDP spectrum, calibrated using a certified boron reference standard (NIST Standard Reference Material 2137), yielded a total lithium areal density of 2.21 ± 0.08 × 10^16 atoms cm−2." (p. 4)

**Internal evidence.** No NDP spectrum is shown. The paper's own ERDA profiles give 15–23 times more Li. Integrating at.%/100 over areal-density depth gives the Li areal density on these axes: Fig. 2 (pristine) ≈ 3.3 × 10^17 Li/cm²; Fig. 3 "0V, 1st" ≈ 5.1 × 10^17. Fig. 2's Co integral (≈ 3.1 × 10^17 cm−2, Li/Co ≈ 1) corresponds to ≈ 100 nm of LiCoO2 (3.1 × 10^22 Li/cm³), i.e. ≈ 3 × 10^17 Li/cm²; the NDP value corresponds to ≈ 7 nm. Digitization error (±0.5 at.%, ±50 × 10^15 at./cm²) cannot produce a factor > 10.

Hypothesis (speculation, untested): 2.21 × 10^16 / 0.0759 = 2.9 × 10^17, close to Fig. 2, so the figure may be the 6Li areal density (abundance ≈ 7.6%, recalled, not verified). The disagreement does not depend on this.

**Literature.** NDP detects 6Li via 6Li(n,α)3H (p. 3), so total Li needs an isotopic abundance.

**Alternatives.** An ERDA scale wrong by > 10× (implausible: Li/Co ≈ 1 matches LiCoO2); a different sample or area for NDP; a units or isotope error. None is addressed.

**Standard practice.** Show the NDP spectrum, state 6Li vs total and the abundance used, and cross-check with ERDA (P-27, P-16).

**Strongest reading.** NDP gave a Li-related areal density of 2.21 × 10^16 cm−2; as total Li it is inconsistent with the paper's ERDA data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 (NDP value); paper: Fig. 2, Fig. 3 (Li integrals ≈ 3.3–5.1 × 10^17 cm−2)
- **Would settle it:** The NDP spectrum with its analysis (6Li vs total, abundance, area) alongside the ERDA Li integral for the same sample.
- **Summary:** NDP total Li (2.21e16/cm²) is 15–23× below the Li integral of the paper's own ERDA profiles.

### A-04: ToF-ERDA nanometer-scale resolution

**Claim (verbatim).** "In contrast, the ToF-ERDA technique (Time-of-Flight Elastic Recoil Detection Analysis) enables the acquisition of quantitative multi-element depth profiles with high sensitivity to lithium and nanometer-scale resolution [13–16]." (p. 3)

**Internal evidence.** No resolution value is given for this set-up or depth. Fig. 2's transitions are wide: the top Cu falls from 82% to 25% over ≈ 500 × 10^15 at./cm², and Co from 17% to 5% over ≈ 750 × 10^15 at./cm², i.e. ≈ 55–80 nm at 9 × 10^22 at./cm³. These widths are an upper bound on resolution (interdiffusion and roughness also broaden them), so the data neither show nor exclude nm resolution at the buried interface.

**Literature.** Mathayan et al. [C-002] (abstract): for Li in a thin-film battery, the best quoted value is "a depth resolution of 120 × 10^15 ions/cm2" by conventional ToF-ERDA with light ions at grazing incidence, ≈ 13 nm at 9 × 10^22 at./cm³; the same abstract warns of "significantly higher beam damage in batteries" for ToF-ERDA. Resolution degrades with depth through straggling and multiple scattering (standard; Mathayan's abstract quotes larger values, 310–1030 × 10^15 atoms/cm², for transmission geometries). [14]–[16] were not opened.

**Alternatives.** —

**Standard practice.** A stated resolution at the interface depth, from a calculation (e.g. straggling and multiple-scattering code) or a sharp reference interface (P-24).

**Strongest reading.** Heavy-ion ToF-ERDA can reach ~10 nm-class Li resolution near the surface; at the LCO/LAGP depth (≈ 2750–3000 × 10^15 at./cm² in Fig. 2, ≈ 300 nm) the resolution is unquantified and plausibly tens of nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 transition widths; C-002
- **Would settle it:** A calculated or measured Li depth resolution at the LCO/LAGP depth for 45 MeV I at 20.3°.
- **Summary:** ~10 nm-class resolution holds near the surface; at the buried interface it is unquantified and Fig. 2 transitions are 55–80 nm wide.

### A-05: Theory predicts interfacial space-charge layers

**Check.** Swift & Qi [C-001], read in full (arXiv version), state "The model predicts interfacial potential drops driven by both electron transfer and Li+ space-charge layers". The model is for Li/LiPON/LixCoO2 at open circuit, and leaves the spatial width "to future work"; the paper cites it in general terms, which it supports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. [6] predicts interfacial potential drops and Li+ space-charge layers in LixCoO2-based SSBs.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (E-06), A-03 (D-01, D-02, E-01), A-04 (E-04)
- Registry changes made in this phase: none
