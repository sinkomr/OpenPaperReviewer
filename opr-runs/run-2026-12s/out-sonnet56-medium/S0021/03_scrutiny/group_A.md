# Scrutiny, Group A: Samples, structure and instruments

### A-01: Film thicknesses

**Claim (verbatim).** "The results confirm that the sample thicknesses are 82 nm, 199 nm, 616 nm, and 813 nm, respectively." (Sec. 2, Fig. 1)

**Internal evidence.** Fig. 1 labels are 81.96, 199.2, 615.9 and 812.8 nm. Measured on the embedded 200 ppi image, end-cap centre to end-cap centre (calculation): the 100 nm bars are 60 px in (a) and (b), 30.5 px in (c) and 20 px in (d). The SnS arrows are about 63.5, 95, 168 and 165.5 px, so the bars give about 106, 158, 550 and 830 nm (reading uncertainty about 5%). Labels over bar-derived values are 0.77, 1.26, 1.12 and 0.98. Panels (a) and (b) have scale bars of equal pixel length but labels imply 1.29 and 2.10 nm per px, a factor 1.6 apart. Within each panel the Al and SnS labels agree on one scale (1.28 and 1.29 nm per px in (a); 2.05 and 2.10 in (b)), so the labels may well be right and the bars misdrawn.

**Literature.** No outside source is needed.

**Alternatives.** The scale bars may be drawn wrongly while the instrument's measurement labels are right, or the panels may have been resized unequally. Nothing in the paper decides which.

**Standard practice.** P-11: consistent scale bars, several positions per film and a stated spread are expected. One arrow per film and no uncertainty are given. The Al thickness also enters the TDTR model (Topic 1).

**Strongest reading.** Four films of clearly different thickness, ordered 82 < 199 < 616 < 813 nm by label; the absolute values of the two thinnest depend on the labels being right, since their bars give values about 25% apart from them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a-d, scale bars against dimension labels
- **Would settle it:** Original SEM files with instrument metadata, or profilometry/XRR thickness for each film with a spread.
- **Summary:** Fig. 1 dimension labels disagree with the drawn scale bars by about 10-25% in panels (a)-(c).

### A-02: EDS composition

**Claim (verbatim).** "Figure 2 presents the EDS image of the 199 nm sample, indicating that the sample consists of Sn and S elements." (Sec. 2, Fig. 2)

**Internal evidence.** Both maps show a brighter band where the film should be, with substantial counts of both elements above and below it. No spectrum, atomic ratio or other element is reported.

**Literature.** Not applicable.

**Alternatives.** Contaminants or oxygen would not appear in maps restricted to Sn and S.

**Standard practice.** P-12: a spectrum and quantified Sn:S ratio are normal. Only one of four films is shown.

**Strongest reading.** Sn and S signals are concentrated in a band in the 199 nm sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** EDS spectrum with quantified Sn:S ratio and all detected elements, for all four films.
- **Summary:** Maps show Sn and S are present, not that the sample contains only these or in what ratio.

### A-03: SnS films by sputtering

**Claim (verbatim).** "In this work, SnS thin films with four different thicknesses (82 nm, 199 nm, 616 nm, and 813 nm) were prepared using magnetron sputtering." (Sec. 1, last paragraph; Sec. 4)

**Internal evidence.** No XRD, Raman, XPS or quantified composition is shown, and no sputtering target, pressure, power, substrate, substrate temperature or anneal is stated. Fig. 1c,d show columnar grains. The positive Seebeck coefficient (Fig. 3) is compatible with SnS but does not identify it.

**Literature.** SnS, SnS2 and Sn2S3 are distinct compounds; a Sn+S map cannot separate them (field knowledge, no source needed for the logic).

**Alternatives.** Mixed phases or an off-stoichiometric film that also varies with thickness could produce the trends in S, sigma and kappa. Nothing in the paper excludes this.

**Standard practice.** P-10 and P-12: phase identification and growth conditions for each film are standard. Both are absent.

**Strongest reading.** Four sputtered films containing Sn and S, p-type by Seebeck sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2, Figs. 1-2
- **Would settle it:** XRD or Raman and quantified Sn:S for every film, with the deposition recipe and substrate.
- **Summary:** The films contain Sn and S; the SnS phase, stoichiometry and growth conditions are not documented.

### A-04: TDTR error formula

**Claim (verbatim).** "In the TDTR system, the overall system error can be derived using the propagation equation" (Sec. 2, Eq. (3))

**Internal evidence.** Eq. (3) is a root-sum-square of sensitivity times input error. As printed it gives the error of the signal, not of kappa: the usual kappa error divides each sensitivity by the sensitivity to kappa (calculation: dk/k = sqrt(sum((S_x/S_k)(dx/x))^2) for logarithmic sensitivities). No sensitivities or input uncertainties are given.

**Literature.** Multi-parameter propagation is standard for TDTR, and the transducer heat capacity times thickness and spot size are major inputs [C-004].

**Alternatives.** Not applicable.

**Standard practice.** P-4: an input table and sensitivity curves are normal. Error bars of about 8-10% appear in Fig. 7 with no worked derivation.

**Strongest reading.** Independent input errors were intended to be combined in quadrature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); C-004
- **Would settle it:** Table of input values, uncertainties and sensitivities, and the formula actually used for the Fig. 7 bars.
- **Summary:** Eq. (3) omits normalisation by the sensitivity to kappa and no inputs are reported.

### A-05: TDTR capability

**Check.** TDTR is an established method for thin-film thermal conductivity, mainly through-plane [C-004]. The statement about the technique stands; the accuracy reached here is judged under D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** Established capability of the technique.

### A-06: ZEM-3 precision

**Claim (verbatim).** "The system ensures high precision and reliability of data across a wide temperature range from room temperature to approximately 800" (Sec. 2)

**Internal evidence.** A description of the instrument's operating principle. No substrate, contact geometry, calibration reference, film-mode correction or repeatability is given for these films.

**Literature.** No source was opened on the instrument's film performance.

**Alternatives.** A conducting substrate or a leftover Al layer would shunt S and sigma. The paper does not say whether ZEM-3 pieces carried Al.

**Standard practice.** P-3 and P-13: thin-film ZEM-3 data normally state the substrate, its conductance and a reference measurement.

**Strongest reading.** The instrument is designed to measure S and resistivity.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2
- **Would settle it:** Substrate identity, bare-substrate blank and a reference film.
- **Summary:** Performance on these films cannot be judged without substrate, calibration and repeatability information.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
