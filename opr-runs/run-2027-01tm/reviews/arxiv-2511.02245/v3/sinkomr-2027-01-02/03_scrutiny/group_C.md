# Phase 3: Group C, Cluster-model analysis

### C-01: Negative ∆

**Claim (verbatim).** "The Ni 2p core level and L-edge XAS spectra are analyzed by charge-transfer (CT) cluster model calculations using the experimental Udd , and it shows that NiTe2 exhibits a negative CT energy ∆." (Abstract; Fig. 8)

**Internal evidence.** Fig. 8a shows that for ∆ = 0 to +2 eV the calculated 2p satellites move to the wrong energies and grow, while ∆ between about −3.5 and −2.0 eV follows the data far better. Fig. 8b (XAS) discriminates weakly. The ligand-hole weight (Table III, p. 7) follows.

**Literature.** The authors' companion study of CoTe2 applies the same analysis and also obtains negative ∆ [C-012]; it is not independent.

**Alternatives.** A different Udd, core-hole potential or Slater reduction could shift the best ∆; Udc is not stated and Udd is not varied against the spectra (claim C-05). A sign change would need these to move ∆ by more than 2 eV, which the paper does not test.

**Standard practice.** P-10 and P-11: parameters and fit measure should be listed; needed for the value (C-02) more than for the sign.

**Strongest reading.** In a three-configuration NiTe6 cluster with the stated parameters, ∆ is negative.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Summary:** Within the stated cluster model, non-negative ∆ visibly misplaces the Ni 2p satellites.

### C-02: ∆ = −2.8 eV

**Claim (verbatim).** "it is confirmed that the Ni 2p3/2 and Ni 2p1/2 PES satellites to the main peaks as well as the Ni L-edge XAS satellites show the least deviation compared to the experiment for ∆ = -2.8 eV." (Sec. III, p. 8, Fig. 8)

**Internal evidence.** In Fig. 8 the curves for −3.5, −3.0, −2.8 and −2.5 eV are very similar by eye and none reproduces the satellite shape (a split doublet against one broad peak, Fig. 6a). No residual is given and no interval is quoted. Only one parameter is varied at a time.

**Literature.** Fujimori-type conventions for ∆ are cited (refs. 72–74); not needed for this point.

**Alternatives.** Correlated parameters (∆, Teg, Udd, Udc, 10Dq) can trade off; one-at-a-time scans cannot show that the optimum is unique.

**Standard practice.** P-11 requires a fit measure and ranges; the claim needs it because p. 10 compares |∆| = 2.8 with Udd = 3.7 eV.

**Strongest reading.** ∆ is negative, of order −2 to −3.5 eV in this parameterization; the multiplet-referenced ∆eff is about −1.25 eV (from ∆C = −1.55 eV), which the paper does not state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** A stated fit residual over a multi-parameter grid, with Udc given and parameter intervals.
- **Summary:** Negative ∆ of a few eV is shown; −2.8 eV is not distinguished from its neighbours by any measure.

### C-03: Calculations match the spectra

**Check.** Peak positions and main intensities agree. In Fig. 6a the calculation gives two satellite maxima near 858.5 and 861 eV where the data have one broad feature, and overshoots the 877 eV satellite; in Fig. 6b the calculated L3 peak lacks the high-energy side of the data. Strongest reading: a fair qualitative match.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a, 6b
- **Would settle it:** Residual curves, or a model with extended ligand states or non-local screening.
- **Summary:** Main peaks match; satellite shape and the L3 high-energy side do not.

### C-04: No Slater reduction

**Check.** The text says Fk and Gk were varied together, but the labels of Fig. 7b read Fk = 1.0 while Gk runs from 1.0 to 0.1; Fig. 7a varies both. XAS curves are nearly indistinguishable, so the choice rests on the 2p satellite. Unreduced integrals are unexpected for a covalent telluride; the companion CoTe2 study finds 0.5 [C-012] and NiO here uses 0.8. Strongest reading: 2p PES disfavours strong reduction of Fk and Gk.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; C-012
- **Would settle it:** Redo Fig. 7b with Fk and Gk varied together and give residuals.
- **Summary:** Fig. 7b varies only Gk in XAS, and the preference is judged by eye.

### C-05: Independent check of Udd

**Claim (verbatim).** "we use the obtained Udd value in charge-transfer cluster model calculations to simulate the Ni 2p core-level PES and L-edge XAS spectra of NiTe2 to independently check its validity." (Sec. III, p. 6)

**Internal evidence.** Udd is 'fixed to 3.7 eV' (Sec. II). Figs. 7 and 8 scan Fk, Gk and ∆; the Udd curves of Fig. 10 show model dn, not spectra. Obtaining a reasonable match with ∆, Teg and 10Dq free shows consistency, not that 3.7 eV is preferred. Page 10 states the approach 'provides a valid estimate of Udd'.

**Literature.** No reference is cited for the validation.

**Alternatives.** Other Udd values with adjusted ∆ and Teg may fit equally well.

**Standard practice.** P-11: a parameter is validated only if varying it worsens the fit.

**Strongest reading.** The spectra can be modelled with Udd = 3.7 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 7–10, Figs. 6–8
- **Would settle it:** Udd scans of the 2p PES and XAS at re-optimized ∆ and Teg, as done for NiO in Fig. 9a.
- **Summary:** Udd is held at 3.7 eV in every comparison with spectra, so nothing tests it.

### C-06: NiO as positive-∆ insulator

**Claim (verbatim).** "A comparative analysis of NiO L-edge XAS confirms its well-known strongly correlated CT insulator character, with a larger Udd and positive ∆." (Abstract; Fig. 6c)

**Internal evidence.** Fig. 6c reproduces the L3 shoulder and the L2 doublet with positive ∆, with widths narrower than the data. The numerical values are a separate claim (C-07).

**Literature.** That NiO is a correlated charge-transfer insulator is textbook knowledge; refs. 66–70 were not opened here and no negative point rests on them.

**Alternatives.** None that would change the accepted character of NiO.

**Standard practice.** Adequate for a benchmark.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** NiO's charge-transfer character is established and the calculation with positive ∆ reproduces its XAS.

### C-07: NiO parameters optimal

**Claim (verbatim).** "The results confirm that the least deviation between calculated and experimental spectra is obtained for Udd = 7.0 eV and ∆ = 6.0 eV." (Sec. III, p. 8, Fig. 9)

**Internal evidence.** In the 300 dpi crop of Fig. 9a the five Udd curves coincide by eye; in Fig. 9b only small changes in the L2 doublet and shoulder weight appear at ∆ = 3–4 eV. No residual is given. The text also cites Fig. 10 here, which is a different plot.

**Literature.** 7.0 eV is taken from earlier work (refs. 66, 67; could not be accessed).

**Alternatives.** Any Udd in the scanned range describes the data about equally.

**Standard practice.** P-11.

**Strongest reading.** NiO XAS is compatible with Udd = 7 eV and ∆ = 6 eV taken from the literature; it does not determine them.

**Severity.** p. 7 states that Udd = 7.0 eV is taken from earlier XAS calculations (refs. 66, 67), and NiO's charge-transfer character with a larger U is established independently of Fig. 9 (C-06). Only the word 'confirm' on p. 8 has to change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Would settle it:** Residuals against Udd and ∆ for NiO, or NiO 2p PES, which is more sensitive.
- **Summary:** The Udd = 4–8 eV and ∆ = 3–7 eV curves are nearly indistinguishable at the plotted scale.

### C-08: NiTe2 ground-state weights

**Check.** The weights sum to 100% and give dn = 8×0.195 + 9×0.574 + 10×0.231 = 9.04, matching the square in Fig. 10. Table III rounds this to 9.1, which should read 9.0. The result is a property of the model at the chosen parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III, p. 7
- **Summary:** A model output consistent with the stated negative ∆; it inherits the parameter uncertainty.

### C-09: Effective negative-∆ threshold

**Check.** At Teg = 5 meV, dn, the spin moment and the XAS change abruptly at ∆C, which is the multiplet-referenced zero of ∆. Table IV prints '0.4.2%' for 4.2%, and p. 10 writes ∆ = 1.5 eV where −1.5 eV is meant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 10, 12; C-012
- **Summary:** The small-hybridization calculations show the jump at ∆C = −1.55 eV.

### C-10: NiO d count in the text

**Check.** NiO's weights (85.0, 14.6, 0.4%) give 8.15. The value 9.1 is the NiTe2 entry. An evident slip; no conclusion uses it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III, Fig. 10
- **Would settle it:** Correcting the sentence.
- **Summary:** Table III gives 8.14 and Fig. 10 shows about 8.15 for NiO.

### C-11: d count raised by nearly one

**Claim (verbatim).** "The dn count on the Ni site increases by nearly one electron in NiTe2 due to negative-∆ and a reduced Udd ." (Conclusions, p. 10; Abstract)

**Internal evidence.** dn = 9.04 from the weights. Fig. 10 shows that both lower ∆ and lower Udd raise dn. The green curves also show that Udd is the smaller lever: at ∆ = −2.8 eV, Udd = 6 eV still gives about 8.86. Page 10 also says 'more than one electron', which the numbers support only marginally.

**Literature.** Same analysis as the companion study [C-012].

**Alternatives.** The count is model-dependent: a cluster with a fully occupied ligand shell defines dn relative to formal Ni2+.

**Standard practice.** Adequate for a model statement.

**Strongest reading.** As written, as a model result; negative ∆ is the main cause.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, Table III
- **Summary:** The model gives 9.04 against 8 formal and 8.15 in NiO, and both ∆ and Udd act in that direction.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
