# Phase 3: Group E, Conclusions, outlook and availability

### E-01: Domains suitable for SOT

**Claim (verbatim).** "buffered samples yield well-defined, out-of-plane, magnetic domains suitable for spin-orbit torque induced manipulation as determined by X-ray photoemission electron microscopy." (Abstract)

**Internal evidence.** Wide-terrace buffered films show maze domains (D-02). The abstract's sentence is conditioned on minimizing the terracing, so the irregular domains of the narrow-terrace film (Fig. 8c,f) do not count against it. No current is applied and no torque or wall motion is measured; PEEM cannot determine suitability for SOT manipulation.

**Literature.** SOT switching of perpendicular magnets on TIs through an insertion layer is reported [C-004] (abstract), so the goal is plausible.

**Alternatives.** Current shunting in the metal stack, spin absorption in the buffer and pinning could each prevent manipulation; none is measured.

**Standard practice.** A current-driven measurement (P-14).

**Strongest reading.** Buffered films on wide-terrace Bi2Se3 have perpendicular maze domains, a starting point for SOT experiments.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; no transport data
- **Would settle it:** Harmonic Hall or current-induced domain motion on patterned devices.
- **Summary:** Domains are shown for wide-terrace films; suitability for SOT manipulation is not tested.

### E-02: Ta orders better than Mo

**Check.** Fig. 8a looks somewhat more regular than 8b and its FFT ring is clear in both. This rests on one image of one sample per buffer, and the quantitative width measure is unreliable (D-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a-b
- **Would settle it:** Several fields and samples per buffer.
- **Summary:** A modest visual difference from one image each.

### E-03: Pinning and spin-transparency trade-off

**Claim (verbatim).** "resulting in some trade-off between terrace-induced pinning and transparency to the spin-current generated in the TI." (Conclusions, p. 9)

**Internal evidence.** No spin-current transmission is measured for any buffer. The introduction cites a spin diffusion length of about 2 nm for Ta [C-002]; nothing is given for Mo, and pinning is not measured (D-05). Marked not headline: title and abstract do not depend on the trade-off; it qualifies the choice between buffers.

**Literature.** [C-002] reports Ta spin diffusion length of about 2 nm; it does not compare with Mo.

**Alternatives.** Mo, being lighter and thinner, may well be more transparent, but this is expectation. The introduction (Sec. I, p. 1) gives the basis for expecting loss in a thicker Ta layer (exponential decay with a length of about 2 nm); the title, abstract and other conclusions do not depend on the trade-off, so a caveat is enough.

**Standard practice.** Spin-torque efficiency versus buffer (P-14).

**Strongest reading.** A trade-off is a hypothesis worth testing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Conclusions; no transport data
- **Would settle it:** SOT efficiency measured with each buffer.
- **Summary:** Neither spin transparency nor pinning was measured.

### E-04: Quality as on Si

**Claim (verbatim).** "We achieve a similar degree of sample quality of magnetic films as those grown on standard Si/SiO2 substrates using Ta and Mo buffer layers" (Conclusions, p. 9)

**Internal evidence.** PMA fraction matches the Si series (Fig. 5a). HK does not: about 0.65 T for Ta up to 5 nm and 0.72 T at best for Mo, against 0.80 T on Si (10-19 % lower), with parity for Ta only at 10 nm, which the paper says would screen the spin signal. The Ta-buffer moment is about 20 % lower (B-01), and domain widths are not compared like for like (D-07).

**Literature.** None.

**Alternatives.** 'Similar' may mean the PMA fraction alone, for which it holds.

**Standard practice.** Same metrics on both substrates; done for magnetometry. (P-2, P-7)

**Strongest reading.** Buffered films on Bi2Se3 reach the Si reference in PMA fraction but not in anisotropy at usable buffer thickness.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a-c
- **Would settle it:** State which metrics are meant and give the values side by side.
- **Summary:** PMA fraction matches Si; anisotropy field, and the Ta moment, are lower.

### E-05: SOT outlook

**Check.** A hedged outlook extending one Bi2Se3 growth study, without torque measurements, to the Bi2X3 class. Nothing here tests it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: no transport data
- **Would settle it:** A current-driven experiment.
- **Summary:** An outlook the data here do not test.

### E-06: Data availability

**Check.** Reference [43] and supplement ref. [7] give the identifier as 'https://doi.org/TBD' in this version, so the data and models cannot be reached. The ISIS raw-data DOIs are given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ref. [43]
- **Would settle it:** The repository DOI.
- **Summary:** The repository DOI is a placeholder in v1.

### E-07: No oxidation from XAS

**Check.** The Co XAS spectrum is S Fig. 2 (the sentence "as shown in Fig. 2" breaks across a page). It shows single L3 and L2 peaks with no oxide shoulder. It is one spectrum, and it sits in some tension with the PNR fit's top-layer loss attributed to oxidation (C-05), on samples that may differ in capping history.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S Fig. 2, S p. 3
- **Summary:** The supplementary Co spectrum shows no oxide shoulder.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
