# Group C: Magnetism

Passages re-read: pp. 7–8; Fig. 6 (Fig. 6c also at 250 dpi); Fig. S5 and SI p. 17; Figs. 2–3 for the structural comparisons; ref. 1 abstract (04_references/ref_1.md), ref. 14 abstract (04_references/ref_14.md).

### C-01: FM with transition near 85 K in the 10^-5 Torr films

**Check.** The FC M–T curves in Fig. 6a rise steeply below ~85 K for all three films, and the M–H loops (Fig. 6b–c) show hysteresis at 10 K. That is ordinary evidence for FM in strained LCO. Tc was not determined from the data: the dashed line marks the literature value (P-32). Above Tc the curves sit at a small non-zero level (~0.03–0.06 μB/u.c.), possibly residual background, which is not discussed (P-30). Neither point changes the claim as worded ("near 85 K").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: LCO_poly shows no transition near 85 K

**Check.** Fig. S5a–b shows a nearly flat FC M–T for LCO_poly (~51–53 emu/cm3 from 5 to 350 K) without the 85 K onset, and Fig. S5c shows hysteresis at 300 K. The observation is plain. The attribution to metallic Co is offered as a likelihood only, so it is not part of this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Ms values 1.1, 0.65, 0.8 μB/u.c.

**Claim (verbatim).** "LCO_200 exhibits the strongest FM behavior, reaching a saturation magnetization (Ms) of ∼1.1 μB/u.c. ... In contrast, LCO_0 and LCO_400 display much weaker saturation magnetizations (∼0.65 μB/u.c. and ∼0.8 μB/u.c., respectively)." (p. 7)

**Internal evidence.** Read from Fig. 6b at 5 T: ~1.12, ~0.66 and ~0.78 μB/u.c. The figure agrees with the text. Converting Fig. S5d (emu/cm3) with the 57.43 Å3 cell: 175 emu/cm3 ≈ 1.08 μB/u.c., so the two figures are consistent. Not stated: how the STO diamagnetic background was removed, the film area and thickness used for normalisation, and any uncertainty (P-29, P-30, P-3). A ±5 % thickness error (XRR gives "~30 nm") moves every Ms by ±5 %. That does not change the ordering. The high-field slopes in Fig. 6b are small, consistent with a linear background having been subtracted.

**Literature.** See C-05 for the comparison with other work.

**Alternatives.** The ordering could be an artefact of normalisation if the film thicknesses differed. XRR gives ~30 nm for all, which limits this. Contamination is not excluded by a control (P-31). The LCO_poly film shows ferromagnetism up to room temperature that the SI attributes to metallic Co. The perovskite films show the 85 K onset and little moment above it, so a large contamination contribution is unlikely.

**Standard practice.** Report the bare-substrate background, the volume normalisation and an uncertainty, and ideally a second film per condition (P-29, P-30, P-17). These are needed for the 30–40 % differences to be treated as quantitative. They are not needed for the ordering, which is large.

**Strongest reading.** As written, for the single films measured: Ms(LCO_200) ≈ 1.1 > Ms(LCO_400) ≈ 0.8 > Ms(LCO_0) ≈ 0.65 μB/u.c., with unstated uncertainty.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, Fig. S5d

### C-04: Coercive-field ordering

**Check.** Read from Fig. 6c (250 dpi): the zero crossings are about ±0.17–0.20 T for LCO_200, ±0.28–0.30 T for LCO_400 and ±0.33 T for LCO_0. This matches ~1960 Oe, ~2925 Oe and "highest". The LCO_0 value is not given in the text. The remanent field of the magnet after a 5 T excursion, typically tens of Oe in a superconducting magnet, is not discussed (P-50). It is small compared with these differences. The LCO_0 and LCO_400 loops show a kink near zero field, which may indicate a second, softer magnetic component (Q-12). The paper does not comment on it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Ms "closely matching" previously reported values

**Claim (verbatim).** "reaching a saturation magnetization (Ms) of ∼1.1 μB/u.c. (Fig. 6 (b)), closely matching previously reported values for the LCO films under identical strain conditions." (p. 7, ref. 1)

**Internal evidence.** Ms = 1.1 μB/u.c. is measured (C-03). The only source cited for the comparison is ref. 1.

**Literature.** Ref. 1 (Russell et al., 2026) studies stoichiometric LCO films on SrTiO3(001), the same substrate. Its abstract reports "M sat ≈ 0.3 μB/Co" and "H C ≈ 5 kOe" [C-001]. One Co per pseudocubic cell means μB/Co = μB/u.c., so 0.3 is about a quarter of 1.1. That is not a close match. Ref. 1's coercive field is also about 2.5 times that of LCO_200.

**Alternatives.** The full text of ref. 1 could contain a different film with a larger moment, but its abstract describes the magnetic properties as "essentially independent of thickness". Another source may have been intended, and other studies of LCO on STO do report larger moments. As cited, though, the statement is inconsistent with its source.

**Standard practice.** A literature comparison should name the value it compares with, with its conditions (P-51).

**Strongest reading.** Ms = 1.1 μB/u.c. is measured here. The cited source reports ≈ 0.3 μB/Co for LCO on STO.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** The specific value and film in ref. 1 (or another source) that the authors intended, quoted with its growth and strain conditions.

### C-06: Increased oxygen incorporation strengthens FM up to 1.1 μB/u.c.

**Claim (verbatim).** "Increased oxygen incorporation ... strengthens ferromagnetism up to a saturation magnetization of ≈1.1 μB/u.c." (Abstract)

**Internal evidence.** Only one pair supports it: LCO_0 (larger c, inferred to be more oxygen-deficient) has a lower Ms than LCO_200 (0.65 vs 1.1). LCO_400, which also had atomic oxygen, has an Ms of 0.8. Ms is therefore not monotonic in plasma power, and the paper attributes the drop to mosaicity. Oxygen content is inferred from cOOP, not measured (B-06). There is one film per condition (P-17).

**Literature.** The paper's own introduction notes that the literature is divided. Vacancy-related structures have been proposed to enhance FM (refs 15, 16), while other work finds the strongest response near stoichiometry (ref. 17). The paper's ref. 1 reports only ≈ 0.3 μB/Co for stoichiometric films on STO [C-001]. A simple "more oxygen, more moment" rule is therefore not established in the field.

**Alternatives.** Differences in crystalline quality between LCO_0 and LCO_200 would also explain the Ms difference. RHEED shows LCO_0 is weaker and more diffuse (Fig. 1b), and its rocking-curve intensity is lower (Fig. 3c). So would cation differences below the XPS depth (A-01), or a spin-state change from c/a itself, i.e. strain-type tetragonality rather than oxygen. The equal FWHM of LCO_0 and LCO_200 excludes only the mosaic-spread part of crystalline quality.

**Standard practice.** At least a monotonic series in a controlled oxygen variable, ideally with oxygen measured or a reversible anneal, and more than one film per point (P-11, P-17, P-48).

**Strongest reading.** Between the two films with equal mosaicity, the one grown with 200 W plasma has a smaller c and a 1.7 times larger Ms than the one grown without plasma.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 6d; Fig. 3d; Introduction p. 1; C-001
- **Would settle it:** Ms measured on one film before and after a controlled oxidising or reducing anneal that shifts cOOP, with the cation ratio confirmed unchanged.

### C-07: Oxygen vacancies suppress super-exchange; LCO_200 "without oxygen vacancies"

**Claim (verbatim).** "Oxygen vacancies in the lattice decrease the magnetic moment by suppressing the super-exchange mechanism. In contrast, LCO_200 film grown with atomic oxygen gets a more compact lattice without oxygen vacancies, or much lower than LCO_0, explaining the much higher magnetic moment than LCO_0." (p. 7)

**Internal evidence.** That LCO_200 is "without oxygen vacancies, or much lower than LCO_0" is asserted without measurement. B-02 and the SI's O 1s trend show only that it has the smallest c. The super-exchange mechanism is cited (refs 7–9) and not tested here.

**Literature.** Refs 7–9 (records checked; not opened). As noted under C-06, other cited work (refs 15–16) proposes that vacancies enhance FM, so the mechanism is contested.

**Alternatives.** As for C-06.

**Standard practice.** A mechanism statement would need spectroscopy of Co spin and valence states, e.g. XAS/XMCD, across the series.

**Strongest reading.** The lower Ms of LCO_0 is consistent with the vacancy-suppression picture proposed in refs 7–9. The absence of vacancies in LCO_200 is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p. 7
- **Would settle it:** Co L-edge XAS/XMCD on LCO_0 and LCO_200, showing the change in Co valence and spin state that accompanies the Ms difference.

### C-08: Surface FM unlikely to dominate

**Claim (verbatim).** "although surface-related effects may still contribute, they are unlikely to dominate the magnetic behavior of the present 30 nm thick films. ... no clear correlation is observed in our samples between the AFM-derived surface morphology (or specific surface) and the measured saturation magnetization" (p. 8)

**Internal evidence.** The RMS roughness of 3.31, 3.05 and 1.74 Å against Ms of 0.65, 1.1 and 0.8 μB/u.c. (LCO_0, LCO_200, LCO_400) shows no monotonic relation, as stated. A moment of ~1 μB per unit cell averaged over ~80 unit cells of thickness would need implausibly large surface moments to come from the surface alone. That supports the hedged conclusion.

**Literature.** Ref. 14 is cited for "predominantly volume ferromagnetism". Its abstract describes films of 1–10 unit cells [C-002], and whether it addresses thick films could not be checked (Could not access).

**Alternatives.** Interface (film/substrate) magnetism is a separate possibility and is not discussed. A thickness series would test it.

**Standard practice.** A thickness series is the usual test. Without it the claim rests on argument, which the hedged wording reflects.

**Strongest reading.** As written: the hedged conclusion follows from the size of the moment and the absence of a roughness correlation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 6; C-002

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04 (F-01, F-02, F-03)
- Registry changes made in this phase: none
