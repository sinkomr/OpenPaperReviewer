# Group A: Samples and characterization

### A-01: a 200 nm "native" oxide

**Claim (verbatim).** "Due to natural oxidation, the substrates possess a native SiO 2 surface layer approximately 200 nm thick." (Methods, p. 3)

**Internal evidence.** Asserted; no ellipsometry, microscopy or supplier specification.

**Literature.** Native oxide on air-exposed silicon is a film of order 1–2 nm: one open study describes samples with "a native oxide of 1.6-2nm covering the substrate" [C-019]; native oxide on n+ silicon in ultrapure water saturates at 10 Å [C-020]. 200 nm is about two orders of magnitude more.

**Alternatives.** The wafers may carry a deliberately grown thermal oxide, described wrongly as native. Nothing in the paper distinguishes this.

**Standard practice.** State the oxide as supplied or measured (P-11). No conclusion rests on the number, but a 200 nm oxide under a transparent 200 nm NiO film would matter for any optical interference analysis.

**Strongest reading.** The substrates are oxidized silicon; the oxide may be 200 nm if it was thermally grown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-019; C-020
- **Would settle it:** the wafer supplier's oxide specification or an ellipsometry measurement.
- **Summary:** Native oxide on silicon is about 1–2 nm; a 200 nm layer would have to be thermally grown.

### A-02: film deposition

**Check.** Sputtering conditions are only partly given (no power, pressure or thickness calibration). The EDS spectrum shows Ni, O and Fe, consistent with the stated stack. Deposition as described is ordinary and nothing shown is inconsistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine deposition statement, consistent with the composition data; thickness calibration is not described.

### A-03: polycrystalline NiO with a (111) preference

**Check.** Fig. 1b shows NiO (111), (200), (220), (311), (222) and a weak (400); (111) is the strongest (about 37 against 24 counts/s for (200), read from the plot). That a randomly oriented NiO powder has (200) strongest is my recollection and was not checked in this run; on that basis the film has a moderate (111) preference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The diffraction pattern shows a polycrystalline film with (111) the strongest reflection.

### A-04: "well textured" and "robust antiferromagnetic behavior"

**Claim (verbatim).** "Together, the structural, compositional, and magneto-optical measurements presented in Fig. 1 confirm that the NiO layers are well textured and exhibit robust antiferromagnetic behavior." (p. 4)

**Internal evidence.** Texture: the (200) and (220) reflections reach about 65% and 27% of (111), so the film has mixed orientations. No rocking curve, pole figure or orientation factor is given. Antiferromagnetism: the only film-specific evidence is the loop shift of Fig. 1d, which has its own problem (A-07). EDS says nothing about magnetic order.

**Literature.** NiO is antiferromagnetic below about 523 K, which the paper states and which does not depend on these films.

**Alternatives.** A weakly textured polycrystalline film gives the same XRD pattern as described.

**Standard practice.** Quantify texture (rocking curve or pole figure); show the exchange-bias data with raw loops (P-9, P-10).

**Strongest reading.** The layer is polycrystalline NiO with a moderate (111) preference; it is expected to be antiferromagnetic at room temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 1d
- **Would settle it:** a pole figure or (111) rocking curve.
- **Summary:** "Well textured" overstates a pattern with strong (200) and (220) peaks; no texture measure is given.

### A-05: nickel and oxygen in EDS

**Check.** Fig. 1c and its inset table show Ni 46.1 and O 25.7 wt%. Si is 24.6 wt%, so part of the oxygen belongs to the substrate oxide; the claim only says the two elements are present in quantity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The spectrum shows large Ni and O signals.

### A-06: EDS "sensitivity" of about 10%

**Claim (verbatim).** "The iron signal is weak and barely detectable, consistent with the limited sensitivity of EDS for elements with concentrations below approximately 10%." (p. 4)

**Internal evidence.** The inset table gives Fe 0.1 wt%, C 3.6 wt% with the same instrument, so the instrument itself reports constituents well below 10%.

**Literature.** Silicon-drift-detector EDS reaches limits of detection "as low as 0.0005 mass fraction" (0.05 wt%) for most elements and quantifies constituents of 1–10 wt% routinely [C-018].

**Alternatives.** A weak Fe signal can mean little Fe in the probed volume. Calculation, with densities I assume and did not check (NiO 6.67, permalloy 8.7 g/cm³) and uniform X-ray generation through the 220 nm stack: the nominal Py 20 nm / NiO 200 nm should give an Fe/Ni mass ratio near 0.03, while the table gives 0.1/46.1 ≈ 0.002. This is a rough estimate; a different beam energy or depth distribution changes it, though hardly by a factor of ten. It raises the question of the Py thickness or of the quantification.

**Standard practice.** State beam energy and quantification method; do not attribute a low reading to a detection limit that does not exist (P-24).

**Strongest reading.** Fe is detected at a low level.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-018; paper: Fig. 1c
- **Would settle it:** a cross-section EDS or XRR measurement of the Py thickness, with beam energy stated.
- **Summary:** EDS detects elements far below 10 wt%, so the weak Fe signal is not explained that way.

### A-07: the bilayer's shifted hysteresis loop

**Claim (verbatim).** "The Py layer exhibits a symmetric hysteresis loop centered at zero field, while the NiO/Py bilayer displays a clear shift along the field axis" (p. 4, Fig. 1d)

**Internal evidence.** Fig. 1d shows the two loops: Py switches at about ±15 Oe; the Py/NiO loop is centred near +52 Oe. I sampled both embedded traces at 41 heights between M/Ms ≈ −0.8 and +0.6. On both branches the red curve lies 59.06 pixels to the right of the blue one, standard deviation 0.12 pixel (about 0.1 Oe). The two loops therefore have the same half-width (about 15 Oe) and the same branch shapes to within the resolution of the figure.

**Literature.** Exchange coupling to NiO normally raises the permalloy coercivity along with shifting the loop: a polycrystalline NiO/NiFe bilayer with a 52 Oe shift had its coercivity rise from 2 Oe to 30 Oe [C-017]. Those films had a different layer order and growth, so the numbers need not carry over.

**Alternatives.** (a) The two samples really do have indistinguishable loop shapes; unexpected for a single film and an exchange-coupled bilayer. (b) The red curve as plotted is not an independent measurement of the bilayer. The figure cannot separate these.

**Standard practice.** Show the measured loops of both samples, with points and noise, and discuss coercivity as well as shift (P-15, P-23).

**Strongest reading.** The paper plots a bilayer loop shifted by about 52 Oe, a plausible size for exchange bias; the figure does not show that this trace was measured separately from the Py trace.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-017
- **Would settle it:** the raw MOKE loops of both films.
- **Summary:** The bilayer loop matches the Py loop shifted sideways to within 0.1 pixel, so the figure does not establish an independent bilayer measurement.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
