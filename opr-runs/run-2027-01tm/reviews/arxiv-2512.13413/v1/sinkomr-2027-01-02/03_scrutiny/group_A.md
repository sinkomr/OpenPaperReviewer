# Scrutiny, group A: Magnetotransport observations

### A-01: Giant negative MR reaching −90%

**Claim (verbatim).** "we report the discovery of a giant negative magnetoresistance, reaching a remarkable −90% of the resistance at zero magnetic field, R0, in n-type tellurene films." (Abstract)

**Internal evidence.** The number is reached. In Fig. 2c, after removing the 0.08 offsets, ΔR/R0 at 32 T is about −0.98 ± 0.03 (Vtg = 0 V), −0.99 (+0.5 V) and −0.90 (+1 V); the Fig. 3d Vtg = 0 V curve falls from 1.45 kΩ to about 30 Ω. In Fig. 2b the Vtg = 0 to +1 V Hall curves reach −6.4 ± 0.2 kΩ there, which is h/4e² = 6.45 kΩ. Where no plateau is involved the fall is smaller: at Vtg = −4 V it is 6.3 → 3.25 kΩ (−48%) at 21 T, and R is above R(0) at 32 T.

**Literature.** Ref. [28], with overlapping authors, reports for n-type tellurene that at 24 and 32 T Rxy is quantized (ν = 3, 4) "and Rxx also drops to 0", as a hallmark of the quantum Hall effect [C-001].

**Alternatives.** A quantum Hall (Shubnikov-de Haas) minimum gives Rzz → 0 with quantized Rzx and would be counted as ΔR/R0 → −100%. Nothing in the paper separates it. Fig. S2 device 1 is at its zero-field value at 27 T and falls to about 0.25 kΩ by 31 T, a steep edge of a minimum, not a parabola.

**Standard practice.** The headline percentage would be quoted at a field and gate voltage away from quantized states, or from a background with the oscillations removed (P-9).

**Strongest reading.** In some gate settings Rzz at 32 T is ≥90% below R(0) because the device approaches a quantum Hall zero; a smooth negative MR of roughly 50% is present at low density near 21 T. A second device falls from about 2.5 to 0.3 kΩ at 32 T (Fig. S3b) with weaker oscillations, but no Hall data are shown for it, so a quantum Hall origin there can be neither shown nor excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a-c; paper: Fig. 3d; paper: Fig. S3b; C-001
- **Would settle it:** Report ΔR/R0 with the ν = 3, 4 regions marked, and the non-oscillatory background separately, with Rzz and Rzx for the same curve.
- **Summary:** R does fall by 90% or more, but in the main device the largest drops are where the Hall resistance reaches a quantum Hall value; the smooth low-density effect is about half.

### A-02: Record-breaking

**Claim (verbatim).** "This record-breaking effect persists over a wide magnetic field range" (Abstract)

**Internal evidence.** The only support is the list on pp.2-3. Three entries do not match their sources (E-03, E-04, E-05). The paper cites colossal magnetoresistance [3] but gives no number for it.

**Literature.** The paper's comparison is with prior 2D systems (p.4). The colossal magnetoresistance it cites [3] is in bulk-type manganite oxides [C-014], so it is not a counterexample in that class. No search establishing a record, for 2D materials or for n-type Te, is reported.

**Alternatives.** Not applicable.

**Standard practice.** A record claim states the class of system, the field and temperature, and the previous best with its source (P-6).

**Strongest reading.** The fall is large compared with weak-localization and interaction corrections in other 2D conductors at low field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp.2-4; C-006
- **Would settle it:** A defined comparison class with previous best values at stated B and T, or removal of the word record.
- **Summary:** No comparison class with previous best values is established, and three entries of the comparison list do not match their cited sources.

### A-03: Persists over a wide field range

**Claim (verbatim).** "This record-breaking effect persists over a wide magnetic field range (measured up to 35 T) at cryogenic temperatures" (Abstract)

**Internal evidence.** Fig. 2a: at Vtg ≤ −2 V, Rzz has a minimum between 21 and 27 T and then rises, to above R(0) at −4 V. The text on p.6 says this. The figures end at 32 T, not 35 T; Methods gives 42 T with no data shown.

**Literature.** No outside source needed.

**Alternatives.** None needed for the observation.

**Standard practice.** State the field range per gate voltage (P-7).

**Strongest reading.** Negative MR extends from a few tesla to 21-32 T depending on gate voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: Sec. 2.1
- **Would settle it:** A table of onset and turnover field per gate voltage.
- **Summary:** At low density the resistance turns upward above about 21-27 T, and the data shown stop at 32 T.

### A-04: Suppressed away from the Weyl node

**Claim (verbatim).** "is suppressed when the chemical potential shifts away from the Weyl node in the conduction band, strongly suggesting a quantum geometric origin." (Abstract)

**Internal evidence.** Fig. 1e supports weakening from Vbg = 20 to 40 V. In Fig. 2c the drop at 32 T is not monotonic in Vtg (+0.33 at −4 V, −0.98 at 0 V), and near 20 T it is similar from −4 to 0 V before weakening at higher Vtg (offsets removed, ±0.05). The curvature of Fig. 5e does fall with Vtg, but it comes from fits that do not describe the data (D-02).

**Literature.** Negative MR from interaction corrections also grows as the conductance falls [C-002, C-003].

**Alternatives.** Lower density means higher resistance, lower conductance and lower filling factor at a given B. Each changes interaction corrections and quantum Hall features. No measurement separates them from distance to the Weyl node.

**Standard practice.** Plot a model-free amplitude against measured density, and test it against (μB)²δσ/σ (P-10).

**Strongest reading.** The smooth negative MR is stronger at low density. The quantum geometric origin is not shown by this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Fig. 5b,e
- **Would settle it:** ΔR/R0 at fixed filling-factor-free fields against Hall density, compared with the interaction-correction scaling.
- **Summary:** The negative MR weakens at high density on the whole, but not monotonically, and a density dependence does not identify quantum geometry.

### A-05: NMR for electrons, PMR for holes

**Check.** Fig. 1e shows positive MR for Vbg = −10 to −40 V and negative MR at high field for Vbg = 20 to 40 V. This is a useful within-device contrast.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Summary:** Fig. 1e shows the contrast directly.

### A-06: Two-channel fit of the p-type data

**Claim (verbatim).** "are well described by the formula" (Sec. 4, p.15)

**Internal evidence.** Fig. 5a lines follow the data up to about 20-25 T; several data sets turn down above that and the lines do not. The four parameters are not reported.

**Literature.** The cited ref. [27] concerns n-type bilayers [C-009].

**Alternatives.** Any smooth rising function would fit as well without parameter values.

**Standard practice.** Report parameters and fit range (P-2).

**Strongest reading.** The smooth part of the p-type MR is compatible with a two-channel form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** A table of fitted μ and σ against Hall data.
- **Summary:** The fits follow the smooth rise but not the high-field downturns, and no parameters are given.

### A-07: Quantum Hall plateaus

**Check.** Fig. 2b curves flatten near the ν = 3, 4 and 6 lines, less sharply at 6. Rzz approaches zero for the curves at ν = 4 (Fig. 2a). Similar plateaus are reported in ref. [28] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001
- **Summary:** Hall curves flatten at or near h/νe²; Rzz approaches zero at ν = 4.

### A-08: Density range of the top-gate sweep

**Claim (verbatim).** "tuning the top-gate voltage to modulate the carrier density between 2 × 1012 cm−2 to 1 × 1013 cm−2" (Sec. 2.1, p.6)

**Internal evidence.** n = B/(e|Rzx|). At Vtg = −4 V, |Rzx| ≈ 4.3 kΩ at about 11.5 T: n = 11.5/(1.602e-19 × 4300) = 1.7e16 m^-2. At +4 V, |Rzx| ≈ 4.0 kΩ at 32 T: n = 5.0e16 m^-2. Reading uncertainty about 10%. The range is about 1.7e12 to 5e12 cm^-2.

**Literature.** Ref. [28] quotes 2e12 to 1e13 cm^-2 for a back-gate range in another device [C-001].

**Alternatives.** A second, poorly conducting layer could hold extra carriers; no two-carrier analysis is given.

**Standard practice.** Quote Hall densities per gate voltage (P-2, P-7).

**Strongest reading.** Hall density varies by a factor of about three over the sweep.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** A table of Hall density against Vtg.
- **Summary:** The Hall slopes in Fig. 2b give about 1.7e12 to 5e12 cm^-2, not up to 1e13.

### A-09: All curves parabolic

**Claim (verbatim).** "All curves are quantitatively described by a parabolic dependence, ∆Rzz (B )/R0 ∝ −B 2" (Sec. 2.1, p.8)

**Internal evidence.** Fig. 2a,c: at Vtg ≤ −2 V the curves have minima at 21-27 T and rise steeply; others end in a sharp drop or are dominated by oscillations. The paper states the turnover to positive MR (p.6) and analyses the window where negative MR dominates (p.7). Within it a parabola follows the low-density background to about 18-20 T; at high density the oscillations are comparable to the background and no fit quality is shown.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** State the fit range and show residuals (P-12).

**Strongest reading.** At low density, the non-oscillatory background between about 3 and 18 T is roughly quadratic. This narrower form holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c; paper: Fig. 5b
- **Would settle it:** Fits with stated ranges and residuals for every curve.
- **Summary:** Below the turnover the low-density background is roughly quadratic; 'all curves quantitatively' is not shown for oscillating curves or above about 20 T.

### A-10: NMR suppressed in the quantum limit

**Claim (verbatim).** "In the quantum limit, the NMR is suppressed as the electrons become localized by cyclotron motion, eliminating interband contributions" (Sec. 2.1, p.6)

**Internal evidence.** The upturn at low density is clear. At Vtg = −4 V and 32 T, ν = h/(e²|Rzx|) ≈ 25.8/15 ≈ 1.7, so the region circled as n = 0 includes partial filling of more than one level. No test of localization is shown.

**Literature.** None cited.

**Alternatives.** Ordinary positive MR approaching ν = 1-2, as a Shubnikov-de Haas maximum.

**Standard practice.** Identify Landau indices from a fan diagram (P-6).

**Strongest reading.** At low density Rzz rises again at the highest fields.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Filling-factor analysis and activation measurements in the upturn region.
- **Summary:** The upturn is seen, but localization and loss of interband terms are asserted, not tested.

### A-11: Weyl node in the conduction band

**Check.** Fig. 6c shows the crossing in DFT; ref. [28] reports the same conduction-band Weyl node and a π Berry phase [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c; C-001
- **Summary:** Agrees with the paper's DFT and with ref. [28].

## Group A summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
