# Group A: samples, structure and methods

### A-01: layers are amorphous

**Claim (verbatim).** "The layers were deposited at room temperature to minimize thermally activated lithium diffusion during growth, ensuring the formation of an amorphous thin multilayer." (p. 3)

**Internal evidence.** None: no diffraction, microscopy or Raman data. Room-temperature deposition is not by itself a demonstration (P-13); Cu collectors deposited this way are normally crystalline (recollection, not checked).

**Literature.** None cited.

**Alternatives.** The LCO or Fe2O3 could be nanocrystalline.

**Standard practice.** XRD or TEM of the stack.

**Strongest reading.** The layers were deposited at room temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** XRD or cross-section TEM of the measured stack.
- **Summary:** No structural measurement shows the layers are amorphous.

### A-02: stack thickness

**Check.** A nominal value. At about 1e23 atoms/cm3 (assumed), 1e15 at/cm2 is about 0.1 nm, so 450 nm is about 4500e15 at/cm2, which matches where the substrate Al rises in Fig. 2 (4000 to 5000).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent in order of magnitude with the ERDA depth scale.

### A-03: choice of LAGP

**Claim (verbatim).** "LAGP was selected as the solid electrolyte due to its good stability in air and wide electrochemical stability window, which enables reliable processing, particularly in combination with LCO" (p. 3)

**Internal evidence.** None; a literature statement.

**Literature.** Air stability and a stated wide window appear in [19] and [21] [C-005, C-007]; the abstract of [21] reports a LiCoO2 / LAGP / Li coin cell that was charged and discharged [C-007], but nothing read tests the stability of the LiCoO2 / LAGP interface itself. LAGP is reduced at about 2.3 to 2.4 V vs Li/Li+ [C-009], so the window is limited on the anode side, where this stack puts Fe2O3.

**Alternatives.** Not applicable.

**Standard practice.** State the window's limits against the electrodes used (P-29).

**Strongest reading.** LAGP is reported to be air stable and oxidatively robust.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-007; C-009
- **Would settle it:** Cycling or XPS data for this Fe2O3 / LAGP interface.
- **Summary:** Air stability and LCO cell use are reported; the window is limited on the reducing side facing the Fe2O3 anode.

### A-04: NDP total lithium

**Claim (verbatim).** "The NDP spectrum, calibrated using a certified boron reference standard (NIST Standard Reference Material 2137), yielded a total lithium areal density of 2.21 ± 0.08 × 10^16 atoms cm−2" (p. 4)

**Internal evidence.** No NDP spectrum is shown. The paper's ERDA profiles imply far more lithium. Integrating concentration over depth (calculated here from digitised curves): Fig. 2 gives about 3.3e17 Li/cm2 (1000 to 4500e15) and Fig. 3, 0 V 1st, about 5.1e17 (1000 to 6400e15). Hand check: about 17 at.% over 2.6e18 at/cm2 is 4e17 /cm2. That is 15 to 23 times the NDP value, far beyond digitisation error. For scale, 2.21e16 /cm2 is the lithium in about 7 nm of LiCoO2 (3.1e22 formula units/cm3), while Co in Fig. 2 indicates a layer of order 100 nm.

**Literature.** NDP counts the 6Li isotope [C-014].

**Alternatives.** (a) The value is the 6Li areal density, not total Li: with a natural 6Li fraction of about 7.6% (recalled, not checked) 2.21e16 becomes 2.9e17, close to the Fig. 2 integral. This is a hypothesis; an isotope correction is not mentioned either way. (b) The ERDA concentration or depth scale is wrong by more than tenfold, which would undo Figs. 2 and 3. (c) The NDP and ERDA samples differ, against p. 4.

**Standard practice.** Show the spectrum, state the isotope treatment, compare with the second technique (P-26).

**Strongest reading.** NDP gave a count of 2.21e16 /cm2 of something lithium-related; as a total lithium inventory it disagrees with the paper's own profiles.

The registry first marked this headline; it is not: neither title, abstract nor conclusion states the number, and the 9.3% ratio does not use it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2 and 3 against p. 4
- **Would settle it:** The NDP spectrum, the isotope correction used, and the ERDA areal densities in at/cm2.
- **Summary:** The paper's own ERDA profiles imply 15 to 23 times more lithium than the NDP total.

### A-05: NDP method

**Check.** NDP on 6Li is an established quantitative, chemistry-independent method [C-002, C-014, C-020]; total Li follows only with the isotopic fraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established method, with the isotope caveat.

### A-06: nanometre-scale depth resolution

**Claim (verbatim).** "the ToF-ERDA technique ... enables the acquisition of quantitative multi-element depth profiles with high sensitivity to lithium and nanometer-scale resolution" (p. 3; abstract)

**Internal evidence.** No resolution is measured or stated. In Fig. 2 the top Cu signal falls from 90% to 10% of its value between about 900 and 1800e15 at/cm2, roughly 80 to 100 nm at about 0.1 nm per 1e15 (assumption). This width includes real roughness and intermixing, so it bounds how sharp an interface can be seen here. The layers overlap across hundreds of 1e15 (A-07).

**Literature.** [13] calculates best Li resolutions of 120e15 to 1030e15 at/cm2 for several ion-beam set-ups and notes higher beam damage for TOF-ERDA [C-003]; [14] to [16] were not readable [C-024, C-025, C-026].

**Alternatives.** Broad edges from roughness, multiple scattering or the low grazing geometry.

**Standard practice.** State the depth resolution at the depth of the interface (P-24).

**Strongest reading.** ToF-ERDA gives multi-element profiles including Li; nanometre resolution is not shown for this sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-003
- **Would settle it:** A resolution estimate, or measurement on a sharp reference interface at this depth, with the same settings.
- **Summary:** Li profiling is shown; nanometre resolution is not, and the Cu edge spans of order 100 nm.

### A-07: layers resolved

**Claim (verbatim).** "The resulting elemental profiles shown in Fig. 2 clearly resolve the multilayer architecture: Cu identifies the current collectors, Co the LCO cathode layer, P, Ge, and Al the LAGP electrolyte." (p. 4)

**Internal evidence.** The order Cu, Co, P/Ge, Fe, Cu, Al is visible. The layers overlap heavily: Fe peaks near 12 at.% (40 at.% in Fe2O3), the lower Cu near 36 at.%, and Al shows no LAGP feature separate from the substrate.

**Literature.** None needed.

**Alternatives.** Roughness or intermixing.

**Standard practice.** Fit with a layer model (P-18, P-24).

**Strongest reading.** The layer order can be recognised.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** A layer-model fit or cross-section image.
- **Summary:** Layer order is visible; boundaries are broad and Al does not mark LAGP separately.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-07
- Registry changes made in this phase: A-04 headline changed to no (reason in its block).
