# Group A: Loss mechanism and surface processing

### A-01: Oxide TLSs dominate remaining loss

**Claim (verbatim).** "the remaining loss in tantalum-on-silicon (Ta-on-Si) qubits is dominated by two-level systems (TLSs) in the surface oxide of tantalum in the capacitor" (p. 2)

**Assessment.** Evaporated Ta2O5 resonators give loss scaling to the native value (p. 15), and the paper's budget for native-oxide devices puts 73.6% in the capacitor pads (p. 29). Ref. [14] reaches the same attribution [C-001]. For the reduced-oxide qubits the paper's own budget gives the pads 49%, so the statement is about the native-oxide starting point. Evaporated oxide is a proxy for native oxide, which is a note.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Extended Data p. 29; C-001
- **Summary:** Resonator thickness series and the Ref. [14] loss budget support it for native-oxide devices.

### A-02: Loss linear in oxide thickness, no other source

**Claim (verbatim).** "reveals a linear dependence between the loss tangent and the oxide thickness with a y-intercept consistent with no additional sources of loss (Fig. 1c)" (p. 2; Fig. 1c)

**Assessment.** Fig. 1c rises linearly over 1.3–14 nm. Reviewer weighted line fits (values from the text and figure): native+7+14 nm gives intercept (+1.1 ± 0.6)×10^-4; all five points give (-1.2 ± 0.4)×10^-4, which is what the dashed line in the figure shows. An intercept 3 s.d. below zero is not physical for an added loss and suggests the points are not one linear family. The reduced point is plotted near 3.8×10^-4 while the text gives 4.2±0.4, and the native point sits near 2.7 nm while the text says ∼2.5 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, p. 2, p. 15
- **Would settle it:** The fit, its input points and intercept with uncertainty, stated in the text.
- **Summary:** Linear trend holds; the intercept depends on which points are fitted, and two plotted values differ from the text.

### A-03: TLSs distributed through oxide volume

**Claim (verbatim).** "the TLS losses in the Ta2 O5 are distributed throughout the oxide volume, rather than at the metal-oxide interface or oxide surface" (p. 2)

**Assessment.** Thickness scaling shows that most of the loss of thick evaporated oxide grows with volume. The intercept is only fixed to about ±0.6×10^-4 (A-02), about a quarter of the reduced-oxide loss of 4.2×10^-4, so an interface contribution of that size is allowed. Evaporated films may also differ from the native oxide at the buried interface, which this series does not probe. Strongest reading: the volume dominates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** More thicknesses between 1 and 7 nm of the same oxide type, with a fitted intercept.
- **Summary:** A volume term dominates; an interface term of order 10^-4 is not excluded.

### A-04: Evaporated-oxide loss tangents

**Claim (verbatim).** "7 nm = (3.2 ± 0.1) × 10 −3 and tan" (p. 2; Fig. 1a)

**Assessment.** 3.2×10^-3×2.5/7 = 11.4×10^-4 and 5.9×10^-3×2.5/14 = 10.5×10^-4, matching the per-2.5 nm values on p. 15. But those are given as ±1.2×10^-4 (10%) and the total measured losses as (8.7±0.8)×10^-3 and (2.9±0.6)×10^-2 (9% and 21%), against ±0.1 (2–3%) here. The participation ratios of the evaporated layers used in Eq. (4) are not listed, so the subtraction cannot be repeated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 15, Table 3
- **Would settle it:** Participation ratios of the deposited layers and the error propagation.
- **Summary:** Central values are self-consistent; the quoted 2–3% uncertainties do not follow from 10–20% inputs.

### A-05: Oxide reduced to 1.3 nm

**Claim (verbatim).** "we reduce the thickness of the surface oxide from ∼2.5 nm to 1.3 nm" (p. 2)

**Assessment.** Extended Data Fig. 3 plots XPS-derived thickness against exposure time on films. The XPS thickness model and its uncertainty are not given, and no spectrum of a processed device with its thickness is shown. The qubits are exposed up to 10 h, not minutes, so their oxide is expected to be thicker than 1.3 nm (read from Fig. 3 of the extended data trend).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Extended Data Fig. 3
- **Would settle it:** XPS thickness with uncertainty on a witness piece carried through the full qubit flow.
- **Summary:** The thickness is taken from XPS of fresh films; no measurement on the processed devices or XPS analysis is shown.

### A-06: Reduced-oxide loss tangent

**Claim (verbatim).** "The resulting resonators exhibit a surface loss tangent of tan" (p. 2; Extended Data Fig. 4)

**Assessment.** Table 4 lists seven lumped-element resonators; 1/(Q_TLS,0 p_MS) spans 2.6–5.2×10^-4, consistent with the fitted 4.2±0.4. Re-exposure returns the loss to 6.7 and 10.4×10^-4 on the same device, a useful reversibility control (p. 16). Ratio 11.3/4.2 = 2.7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 4
- **Summary:** Seven resonators give (4.2±0.4)×10^-4, 2.7 times below the native value.

### A-07: Reduction matches thickness scaling

**Claim (verbatim).** "consistent with the expected loss tangent based on the observed thickness scaling (Fig. 1c)" (p. 2)

**Assessment.** Halving-type scaling from 2.5 to 1.3 nm gives 1.9×. A line through origin fitted to native, 7 and 14 nm points predicts 4.3×10^-4/nm×1.3 = 5.6×10^-4 against 4.2±0.4 measured (3.5 s.d., or about 2 s.d. if the thickness is uncertain by 0.1 nm). The dashed line of Fig. 1c includes the reduced points, so agreement with it is not a prediction. Piranha, KOH undercut and anneal also change between the two sets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** A fit excluding the reduced points, with the thickness uncertainty propagated.
- **Summary:** Proportional scaling predicts a 1.9-fold reduction, not 2.7; the plotted fit already contains the point it is said to predict.

### A-08: HF etching raises participation; KOH mitigates

**Check.** Extended Data Fig. 5 shows a ∼20 nm step after long HF and a simulated 3.5× rise in p_MA; devices without KOH show higher loss. That comparison also changes HF time and anneal temperature, which is a note.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 5
- **Summary:** Simulation and a resonator comparison support it.

### A-09: 250 °C anneal removes hydrogen; hotter adds loss

**Claim (verbatim).** "The choice of temperature is crucial; at higher temperatures (>250 ◦ C), we observe increased surface loss" (p. 2; Extended Data Fig. 8)

**Assessment.** Extended Data Fig. 8 gives 6.1±0.7 against 4.2±0.4×10^-4, an excess of 1.9±0.8×10^-4. Extended Data Fig. 6 shows Tc suppression and XPS shift after HF, but no spectrum or Tc after the 250 °C anneal. Ref. [19] does not fill this: it removes hydrogen at 500 °C for one hour, says lower values would likely work, and shows no result at 250 °C [C-007]. The low loss of the annealed resonators is indirect evidence that no large hydride loss remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Extended Data Figs. 6, 8; C-007
- **Would settle it:** Tc and Ta4f XPS after the 250 °C anneal.
- **Summary:** 350 °C gives more loss at 2.4 s.d.; removal of hydrogen at 250 °C is not shown, here or in Ref. [19].

## Group A summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
