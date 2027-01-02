# Group E

### E-01: Order-of-magnitude higher ISHE voltage

**Claim (verbatim).** "we observe an order-of-magnitude higher inverse spin Hall effect voltage in the FeSn/Py system compared to a reference Pt/Py film stack." (abstract)

**Internal evidence.** Fig. 5 shows symmetric components in Vmix/Rw of about 34 against 3.9 µA/m, a ratio of 8.8, one spectrum shown for each. What is compared is a current normalized by R and w, not a voltage; one R (20.9 Ω) is given for two very different stacks. The FeSn/Py symmetric amplitude differs strongly between the two field directions (about 40 and 27 µA/m, read), and its resonance field and width differ from the FMR data of the same stack (about 330–345 against 240 Oe; half width 85–150 against 46 Oe).

**Literature.** Mosendz et al. separate ISHE from AMR rectification by line shape, supported by a Py-only control, a spacer test and angle and power checks [C-004].

**Alternatives.** Anisotropic-magnetoresistance or anomalous-Hall rectification with a non-zero phase contributes to the symmetric part; thermal voltages under resonant heating; the Pt seed layer under FeSn.

**Standard practice.** No angle, power or thickness dependence (P-16).

**Strongest reading.** In the one spectrum shown for each, the normalized symmetric rectified signal is about nine times larger for FeSn/Py than for Pt/Py.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 8–9, Fig. 5; C-004
- **Would settle it:** Angle-resolved spin-pumping voltages with both samples’ resistances, lengths and FMR widths.
- **Summary:** A nine-fold symmetric signal per Rw is shown, not a nine-fold ISHE voltage.

### E-02: Normalized charge current 34.3 µA/m

**Claim (verbatim).** "we determined the normalized value IC = 34.3 ± 0.16 µA m−1 for FeSn/Py" (pp. 8–9)

**Internal evidence.** Half the difference of the Fig. 5 symmetric amplitudes reproduces 34 ± 4 and 3.9 µA/m. The formula printed, [Vsym(+H)+Vsym(−H)]/2, would nearly cancel, since the two amplitudes have opposite signs: it must be a difference. ±0.16 and ±0.01 µA/m are far below the visible noise (about 0.3 µA/m for Pt) and the ±field asymmetry of FeSn/Py. The width is given as 2.53 nm, evidently millimetres. Field modulation is described, yet absorption Lorentzians are fitted, and no modulation amplitude or calibration is given, so the absolute µA/m scale cannot be checked (P-3, P-13).

**Literature.** Not a literature claim.

**Alternatives.** Not applicable.

**Standard practice.** Report both field polarities, fit uncertainties and calibration (P-2).

**Strongest reading.** The ratio of roughly nine is readable from the figure; the absolute values and uncertainties are not verifiable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 8–9, Fig. 5, Eq. 6
- **Would settle it:** Raw lock-in signals, calibration and both-polarity fit values.
- **Summary:** Ratio readable; formula, units and uncertainties are wrong or unexplained.

### E-03: Symmetric component as ISHE

**Claim (verbatim).** "the FeSn/Py bilayer exhibits a substantially larger symmetric component compared to the Pt/Py sample, directly indicating an enhanced ISHE voltage" (p. 8)

**Internal evidence.** The symmetric part is larger for FeSn/Py, but so is the antisymmetric part, which the paper assigns to rectification. No argument or measurement bounds the rectification share of the symmetric part.

**Literature.** Mosendz et al. do assign the symmetric part to ISHE, but after showing that a Py-only film has none, that a spacer removes it, and that angle and power dependences fit [C-004]. Line shape alone depends on the rectification phase (reviewer's background knowledge). FeSn/Py also shows strong spin-orbit torques, so it is a structure in which rectification is not small [C-006].

**Alternatives.** AMR and anomalous-Hall rectification, planar Hall effect, thermoelectric voltages, current shunted through the Pt seed.

**Standard practice.** Angle dependence, power linearity, and inverted-stacking or thickness controls are usual (P-5, P-16). Only field reversal is shown.

**Strongest reading.** Part of the signal is odd in field, as ISHE would be; rectification can be too.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 5; C-004
- **Would settle it:** Field-angle and power dependence of the symmetric voltage.
- **Summary:** ISHE is not separated from rectification or thermal signals.

### E-04: Conversion efficiency as a result of the large g

**Claim (verbatim).** "As a result of giant g↑↓eff , the FeSn/Py heterostructure also shows a nearly order-of-magnitude higher spin-to-charge conversion efficiency" (conclusion; introduction)

**Internal evidence.** The paper's own numbers do not give this. Conversion efficiency is defined per unit spin current, so it does not follow from g; and even at equal cone angle the pumped currents differ only by 3.3–3.6. The dc spin current pumped at resonance scales as g↑↓ times the squared cone angle, and the cone angle scales as h_rf/α [C-004], so at equal drive j_s ∝ g/α². Taking α(FeSn/Py) = 23.4 ×10⁻³ and α(Pt/Py) = α_Py + Δα(32 nm⁻²) ≈ 11–13 ×10⁻³, g/α² for FeSn/Py is 0.7 to 1.0 times that of Pt/Py with g = 107 and 32. Using the linewidths visible in Fig. 5 instead (FeSn/Py three or more times wider) lowers the ratio further. A larger g therefore does not by itself give a larger pumped spin current per unit drive here. A ninefold current ratio from g would need an rf field at the FeSn/Py sample about three times that at Pt/Py (reviewer estimate), which nothing indicates.

**Literature.** Mosendz et al. give the spin current and cone-angle dependence [C-004].

**Alternatives.** A nine-times larger signal needs a much larger θSH·λ product of the sink, a different rf field at the sample, or non-ISHE voltages.

**Standard practice.** Normalize by cone angle (P-17). Assumes equal h_rf and similar ellipticity for the two samples; the rf power and field are not stated.

**Strongest reading.** FeSn/Py gives a larger normalized symmetric signal; its size is not explained by g↑↓eff.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 7–9, Eqs. 4–5, Fig. 5; C-004
- **Would settle it:** Calibrated rf field and cone angle for both samples.
- **Summary:** At equal drive the pumped spin current is not larger, since damping rises with g.

### E-05: FeSn a better spin-charge converter than Pt

**Claim (verbatim).** "This enhancement demonstrates that FeSn is a comparatively more efficient spin-charge converter than conventional heavy metal Pt." (p. 9)

**Internal evidence.** No spin Hall angle, spin diffusion length, Edelstein length or conversion efficiency is derived. The comparison is of raw normalized signals, one spectrum shown for each. The FeSn stack also contains a 5 nm Pt seed layer.

**Literature.** The cited version of ref. 16 reports spin-orbit torques in FeSn/Py [C-006]; that is not this measurement.

**Alternatives.** As for E-03; and a different drive and damping (E-04).

**Standard practice.** Conversion efficiency requires the injected spin current (P-8, P-17).

**Strongest reading.** The FeSn stack produces a larger rectified symmetric signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: pp. 8–9
- **Would settle it:** Spin-current-normalized θSH (or θSH·λ) for both materials after removing rectification.
- **Summary:** No conversion efficiency is extracted.

### E-06: Berry curvature as the cause

**Claim (verbatim).** "A large IC and g↑↓eff in FeSn/Py film stack is attributed to its kagome-derived Berry curvature." (p. 9)

**Internal evidence.** Asserted. No calculation, temperature dependence or control connects either quantity to Berry curvature.

**Literature.** The arXiv v2 of ref. 16 reports symmetry of spin-orbit torques; no nodal-line or Berry-curvature calculation was found in it [C-006]. The published version was not opened.

**Alternatives.** All the interface and rectification effects of D-07 and E-03.

**Standard practice.** A tier-3 mechanism needs a discriminating measurement or calculation (P-8).

**Strongest reading.** Nothing in this paper's data bears on Berry curvature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-006
- **Would settle it:** Calculated spin Hall conductivity and interface transmission for this structure, tested against termination or doping.
- **Summary:** No evidence in this paper links the results to Berry curvature.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: E-06 added (attribution of both results to Berry curvature)
