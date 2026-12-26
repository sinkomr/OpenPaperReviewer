# Scrutiny: group A, Samples, processing and measurement

### A-01: barrier thickness

**Claim (verbatim).** "a strained Ge quantum well (16 nm) buried under a 55 nm thick Si0.2 Ge0.8 top barrier" (Sec. II A, p. 2; repeated in Sec. IV, p. 7)

**Internal evidence.** Fig. 1d: Si falls from 16–17 at.% to 2 at.% in a band from about 74 to 89 nm (half depth, ±3 nm), about 16 nm wide as expected for the quantum well. The metal/SiGe interface (V and Ge half-crossing) is at about 56 nm. The well top is therefore about 18 nm below the interface; adding the 7 nm reacted zone gives an original barrier of about 25 nm at most. Fig. 2d (Ta/SiGe) shows the Si-free band from about 112 to 128 nm against an interface near 43 nm, about 69 nm below it (the caption says about 60 nm). The V film reads 38 nm for 40 nm nominal in the same panel, so the Fig. 1d depth scale is not off by the factor of three needed.

**Literature.** Ref. [38] used a wafer of the same design family with a 22 nm Si0.2Ge0.8 barrier and 16 nm well [C-002], close to what Fig. 1d shows. This is a possible explanation, not an established one.

**Alternatives.** A depth-scale error in Fig. 1d (not supported, see above); a Si-depleted layer in the barrier that is not the well (it has the width of the well and is Ge-enriched, and no other such layer appears in Fig. 2d).

**Standard practice.** State the heterostructure wafer used for each sample and check it against the STEM image (P-13). (checklist P-13, P-15)

**Strongest reading.** The Ta/SiGe sample has a barrier consistent with roughly 55–70 nm. The V/SiGe sample does not. The reaction-depth conclusions are measured from the metal interface (Figs. 1d, 2d, 3d) and stand; the barrier thickness enters an argument only in the hedged sentence of Sec. IV ("may compound"), so this is a correction to the sample description.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d; C-002
- **Would settle it:** Wafer identity and a lower-magnification HAADF image of the V/SiGe lamella showing surface, barrier, well and buffer.
- **Summary:** The V/SiGe cross-section shows the Ge well about 18 nm below the metal interface, not 55 nm.

### A-02: barrier composition

**Claim (verbatim).** "the Si0.2 Ge0.8 top barrier of Ge/SiGe heterostructures" (Abstract; Sec. I and II A)

**Internal evidence.** Barrier Si reads about 16–17 at.% in Fig. 1d and 7–10 at.% in Figs. 2d and 3d. Nominal Si0.2Ge0.8 is 20 at.% Si. The paper quotes <2% uncertainty for elements other than the transition metals and Ge.

**Literature.** No outside source needed.

**Alternatives.** Si quantification without standards can be biased; the samples may come from wafers of different design.

**Standard practice.** Give the wafer for each sample and the EDX quantification method (P-5, P-20). (checklist P-13, P-20)

**Strongest reading.** All three heterostructure barriers are Ge-rich SiGe; the value x = 0.8 is nominal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Figs. 1d, 2d, 3d
- **Would settle it:** XRD or SIMS composition of each wafer.
- **Summary:** EDX gives about 17 at.% Si in one barrier and about 8–10 at.% in the other two.

### A-03: step-wise recipe

**Check.** A plain description of the procedure, consistent with Table I; the citation to [50] is judged under B-12.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II C
- **Summary:** A plain description of the procedure, consistent with Table I; the citation to [50] is judged under B-12.

### A-04: EDX uncertainty

**Claim (verbatim).** "carry an uncertainty of roughly 10 % for the transition metals and Ge, while for the remaining elements it is < 2%" (Sec. II E)

**Internal evidence.** No k-factors, standards, specimen thickness or integration width are given. Whether "10 %" is relative or atomic per cent is not said. The figures carry no error bars, which the text states.

**Literature.** Ref. [50] reports EDS low by about 20 atomic per cent in Ta against RBS for a similar material [C-001].

**Alternatives.** Not applicable.

**Standard practice.** State the quantification method and check it on a reference material (P-20). (checklist P-3, P-5, P-20)

**Strongest reading.** Compositions are semi-quantitative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II E; C-001
- **Would settle it:** Quantification details and one standard or RBS cross-check.
- **Summary:** No quantification method, standard or error budget is given, and the units (relative or atomic) are not stated.

### A-05: nominal film thickness

**Claim (verbatim).** "V, Ta, and Nb films with total thicknesses of 30–40 nm were deposited by electron-beam evaporation" (Sec. II C; Table I)

**Internal evidence.** Integrating the metal atomic fraction over depth gives V 23 nm, Ta 12 nm and Nb 25 nm (x_M dz) for the Ge samples. Converting to equivalent pure-metal thickness multiplies by n_layer/n_metal, with n(V)=72, n(Ta)=55, n(Nb)=56 atoms/nm^3 (textbook densities) and n_layer about 63 /nm^3 for Ta–Ge (from the 14.39 g/cm^3 of Ta3Ge2 quoted in ref. [50]). Ta/Ge: 12.1 x 63/55.4 = 14 nm of 30 nm nominal. V/Ge with n_layer <= 72: <= 23 nm of 30. Nb/Ge with n_layer <= 65: <= 29 nm of 40. For the heterostructure films the same integral gives V 32 of 40 nm, Ta 20 of 30 nm, Nb 28 of 30 nm. Uncertainty of the digitisation and depth scale is about ±10%.

**Literature.** [C-001] gives the Ta germanide density and shows that EDS can underestimate Ta.

**Alternatives.** Ta-rich true composition (with the RBS value of ref. [50], 58.5% Ta, the Ta/Ge figure rises to about 21 nm, close to the Ta/SiGe 20 nm); evaporator thickness calibration; depth-scale error; metal loss is unlikely.

**Standard practice.** Calibrate the deposited thickness (XRR or RBS areal density) and close the areal-density balance (P-20). (checklist P-4, P-5, P-14, P-20)

**Strongest reading.** About 30–40 nm nominal was intended; the delivered amount is not verified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2b, 2d, 3b; C-001
- **Would settle it:** RBS areal density of metal on one as-grown film of each metal.
- **Summary:** In the reacted Ge samples the profiles contain much less metal than 30–40 nm, so the thickness, the EDX fraction or the depth scale is off.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
