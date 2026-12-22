# Group A: Samples and structure

### A-01: Film stack

**Check.** Text, Fig. 1(a) and supplement S1 agree. Thicknesses come from a quartz-crystal monitor; no independent thickness check is reported, which matters for Ms (C-01), not for this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; paper: supplement S1
- **Summary:** The stack and growth are described consistently in text, figure and supplement; thickness is nominal, from a quartz monitor.

### A-02: Films are amorphous

**Claim (verbatim).** "The deposited CFA films are amorphous under the present deposition conditions." (p. 2)

**Internal evidence.** The sentence appears in the text and in supplement S1. "Detailed structural analysis" (p. 2) points to Figs. S4 and S5, which are SEM/AFM images and an EDXS spectrum. None of these can tell amorphous from crystalline.

**Literature.** No reference is cited for it.

**Alternatives.** A nanocrystalline or disordered bcc/B2 film would look the same in the data shown.

**Standard practice.** A diffraction scan or a selected-area electron diffraction pattern. The claim needs one (P-5).

**Strongest reading.** The film was deposited without stated heating, so an amorphous or poorly ordered state is plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; paper: supplement S1, S4
- **Would settle it:** A grazing-incidence X-ray diffraction scan of the film on polyimide.
- **Summary:** No diffraction or electron-microscopy evidence is shown; the supplement repeats the sentence and shows only SEM, AFM and EDXS.

### A-03: Composition is Al-rich

**Claim (verbatim).** "confirming an intentionally Al-rich composition (≈ 52 at.% Al)" (p. 2; Fig. S5)

**Internal evidence.** Fig. S5 lists Al 52.9, Fe 18.3, Co 28.8 at.% (weight and atomic percentages recompute correctly). In the spectrum the dominant peak, about 3.6 K counts near 1.75 keV, is unlabelled. The peak at the Al K position is about 0.1 K counts, on its low-energy side; the Fe K and Co K peaks are barely above background. The table omits Ta, Cu and substrate elements, and gives no uncertainty.

The magnetization disagrees with the composition. With Ms = 1.02 × 10^6 A/m (Fig. 4a) and a mean atomic volume of 11.5 Å^3 (from a = 5.69 Å, 16 atoms per cell), the moment is 1.02e6 × 11.5e-30 / 9.274e-24 = 1.27 µB per atom. Only 47.1% of atoms are Co or Fe, so this is 2.7 µB per Co/Fe atom, and 3.1 µB at −0.25%. By comparison 5 µB per Co2FeAl cell, the paper's own value (p. 4), gives 1.01 × 10^6 A/m: the film has the magnetization of stoichiometric Co2FeAl.

**Literature.** The Slater-Pauling maximum for Fe-Co alloys is 2.42 µB per atom, at Fe0.65Co0.35 [C-006]. Diluting with 53% Al should lower the moment, not raise it. The denser packing needed to remove the conflict would be more than 10% even against that maximum.

**Alternatives.** Al over-counted through peak overlap or background under the dominant line; magnetic thickness or area underestimated in Ms. Nothing in the paper separates these.

**Standard practice.** Composition by a method that resolves Al from the neighbouring line and the underlayers (P-25), with an uncertainty.

**Strongest reading.** The target is described as Al-rich and one EDXS quantification returns 52.9 at.% Al. An Al-rich film is possible, but 52 at.% is not confirmed, and it cannot be right together with the reported Ms and thickness.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; paper: Fig. 4(a), p. 5; C-006
- **Would settle it:** Rutherford backscattering, ICP-MS or wavelength-dispersive analysis of the same film, giving Al, Fe and Co areal densities; these also fix the moment per atom.
- **Summary:** EDXS software returns 52.9 at.% Al, but from a tiny Al peak beside a dominant unlabelled one, and the measured Ms is too large for that composition.

### A-04: Inverse-Heusler-like local order in the films

**Claim (verbatim).** "Films with inverse-Heusler-like local order" (Title, p. 1)

**Internal evidence.** The title (and, on p. 1, "an inverse-Heusler–like local environment") assigns local order to the films. The structural data are SEM, AFM and EDXS (Figs. S4, S5). None is sensitive to which atoms neighbour Co or Fe. The text says the films are amorphous (p. 2), that they "lack long-range chemical order", and that the models "do not represent the exact amorphous structure" (p. 4). The order is thus an assumption of the calculation carried into the title.

**Literature.** In the inverse (XA) structure the two like atoms sit on neighbouring sites (0,0,0) and (1/4,1/4,1/4); in L2_1 they sit on (1/4,1/4,1/4) and (3/4,3/4,3/4) [C-007]. The paper's own Al2CoFe cell has the second arrangement (see D-01), so even the model does not show inverse-Heusler order.

**Alternatives.** Random amorphous packing, B2-like (Co,Fe)Al short-range order, or phase separation into Al-poor and Al-rich regions. The Ms close to that of Co2FeAl (A-03) would fit the last. Nothing excludes these.

**Standard practice.** EXAFS at the Co and Fe edges, Mössbauer spectroscopy, NMR or pair-distribution analysis. The claim needs one of them.

**Strongest reading.** The paper uses an ordered Al-rich cell as a model of local bonding, and says so (p. 4). That says nothing about the order present in the films, so no narrower structural claim is supported.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 2, 4; paper: supplement S3, S4; C-007
- **Would settle it:** Co and Fe K-edge EXAFS on the films, fitted against L2_1, XA, B2 and random models.
- **Summary:** No measurement probes local order in the films; the only source is the chosen DFT cell, which the paper says is not the film structure.

### A-05: No cracks up to 0.25%

**Claim (verbatim).** "no observable cracks, delamination, or strain-induced surface buckling up to the maximum applied strain of 0.25%" (p. 2; Fig. S4)

**Internal evidence.** Fig. S4(a) is one SEM image at +0.25%, with no cracks at 20 µm scale. The AFM images have no strain label. Compression, the state in which a film buckles, is not imaged.

**Literature.** None cited or needed.

**Alternatives.** Damage outside the field or below the resolution; not excluded.

**Standard practice.** Images at both strain signs.

**Strongest reading.** No cracking is seen in one field at +0.25% tension.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** SEM or AFM of a film at −0.25%.
- **Summary:** One SEM field at +0.25% shows no cracks; no image under compression, where buckling would be expected, is shown.

### A-06: Applied strain range

**Check.** ε = t/(2R+T) with t = 25 µm gives 0.25% at R ≈ 5 mm, a practical radius. Strain is nominal: radii are not listed, and growth stress is not considered, though the unbent film already has an easy axis along the strain direction (Fig. 2). The statement as written stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; paper: supplement S2
- **Summary:** Bending gives the stated nominal strain by the usual formula; it is calculated, not measured.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
