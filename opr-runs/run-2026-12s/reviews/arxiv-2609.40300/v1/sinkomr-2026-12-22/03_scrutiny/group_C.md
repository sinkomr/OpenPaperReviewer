# Phase 3: Group C, Compliance current and mechanism

### C-01: Compliance dependence

**Claim (verbatim).** "While the VSET remained nearly unchanged, the VRESET gradually shifted toward lower values with decreasing ICC" (2.2, p.7-8, Fig. 2e, S5a)

**Internal evidence.** Fig. 2e, 2f show RESET near -0.57 V (early, 50 mA) and near -1.04 V (100 mA), with V_SET 0.18-0.21 V. Two points cannot show a gradual trend.

**Literature.** Not needed.

**Alternatives.** Different devices or history rather than compliance.

**Standard practice.** Several levels on the same device in random order (P-4).

**Strongest reading.** RESET is at smaller magnitude at 50 mA than at 100 mA early in cycling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, 2f
- **Would settle it:** Fig. S5a data.
- **Summary:** Only two compliance levels are shown; 'gradual' rests on the missing Fig. S5a.

### C-02: No switching below 10 mA

**Check.** Fig. S5b was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.2 (Fig. S5b not supplied)
- **Would settle it:** Fig. S5b.
- **Summary:** Evidence is only in the missing figure.

### C-03: Two RESET regimes at 50 mA

**Claim (verbatim).** "upon further cycling, the VRESET distribution evolved from an initial state to a second state centred near -0.979 ± 0.086 V" (2.2, p.8, Fig. 2f)

**Internal evidence.** Fig. 2f shows two RESET clusters. A histogram carries no cycle order, so 'initially more than 500 cycles' then drift cannot be checked; no V_RESET vs cycle plot is given.

**Literature.** Not needed.

**Alternatives.** Intermittent switching between two states, or two measurement runs.

**Standard practice.** Plot V_RESET against cycle number (P-12).

**Strongest reading.** V_RESET is bimodal at 50 mA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** V_RESET versus cycle number.
- **Summary:** The bimodal histogram is shown; the order in cycle number is not.

### C-04: Secondary filament or accumulation

**Claim (verbatim).** "This effect might be attributed from two possible switching kinetics within the AgBiS2 layer" (2.2, p.8)

**Internal evidence.** Fig. 3 is a schematic. The paper words this as a possibility.

**Literature.** None.

**Alternatives.** Compliance-overshoot history, electrode degradation or heating could shift V_RESET.

**Standard practice.** An imaging or area-resolved test (P-5).

**Strongest reading.** Candidate explanations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Conductive-AFM or area scaling after each regime.
- **Summary:** Two hypotheses are offered and neither is tested.

### C-05: Intrinsic Ag reservoir

**Claim (verbatim).** "resistive switching persists even after the introduction of the thick PMMA blocking layer, consistent with an intrinsic reservoir of mobile Ag species within the AgBiS2 film" (2.2, p.8)

**Internal evidence.** There is no switching to 'persist': the PMMA-free device did not switch (p.5). The top electrode remains Ag in every stack. PMMA thickness is not given and Ag+ blocking is not measured. The Fig. 3 caption itself draws electrode-derived Ag+.

**Literature.** Cation migration through thin polymers is not excluded by any cited source.

**Alternatives.** Ag injected from the electrode through PMMA (electrochemical metallization).

**Standard practice.** An inert top electrode (Au, Pt) is the direct control (P-4).

**Strongest reading.** Switching occurs in Ag/PMMA/AgBiS2/ITO; the Ag source is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: 2.2 p.5-8
- **Would settle it:** Au or Pt top electrode on the same stack.
- **Summary:** Without PMMA nothing switches, the Ag electrode is still there, and PMMA thickness and Ag blocking are not shown.

### C-06: Filament thickness sets RESET

**Claim (verbatim).** "At higher CC, a thicker and more robust filament is formed due to enhanced defect migration and ion accumulation; consequently, a higher VRESET is required" (2.2, p.8-9)

**Internal evidence.** No LRS resistance versus compliance is reported; read from Fig. 2e, the reverse-sweep low-resistance branches at 100 and 50 mA nearly coincide, which does not show a thicker filament at 100 mA. In Fig. 2a the current reaches about 85 mA at +1.2 V, below the 100 mA line; in Fig. 2e the 100 mA trace reaches about 110 mA (read +/-20 mA) while the 50 mA trace clips flat at 50 mA. So the 100 mA 'compliance' may not set the filament. LRS resistance at 0.1 V is about 0.1 V / 8 mA = 12 ohm, comparable to what ITO leads could contribute (my estimate, not verified), so series voltage drop may set the applied V_RESET.

**Literature.** Not checked against a source.

**Alternatives.** Series resistance, Joule heating, device history.

**Standard practice.** R_LRS and I_RESET at each compliance, series resistance measured (P-5).

**Strongest reading.** RESET voltage differs between the two settings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2e
- **Would settle it:** R_LRS and I_RESET versus compliance with the lead resistance subtracted.
- **Summary:** No LRS resistance comparison is given, and at 100 mA the compliance does not visibly limit the current.

### C-07: Filamentary not interfacial

**Claim (verbatim).** "These observations strongly support a filamentary switching mechanism rather than an interfacial one" (2.2, p.9)

**Internal evidence.** Abrupt steps, an ohmic low-resistance state and compliance sensitivity fit a filament. No electrode-area scaling, temperature dependence of R_LRS or local imaging is reported.

**Literature.** The paper cites [53] for candidate mechanisms; it was checked by record only and nothing here rests on it.

**Alternatives.** Compliance-governed multilevel states are also reported for a non-filamentary interface device [C-005].

**Standard practice.** Area scaling of R_HRS and R_LRS is the usual discriminator (P-5, P-7).

**Strongest reading.** The data are consistent with filamentary switching.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 5
- **Would settle it:** Area dependence of HRS and LRS resistance, and R_LRS(T).
- **Summary:** Abrupt switching fits filaments, but no area, temperature or imaging test separates the two.

### C-08: Ag+ migration and filaments govern

**Claim (verbatim).** "Combined electrical measurements and first-principles calculations reveal that defect-assisted Ag+ migration and filament evolution govern the resistive switching process" (Conclusion)

**Internal evidence.** DFT gives low Ag hopping barriers (A-07). The electrical data are consistent with filaments (C-07). No measurement identifies Ag, and the Ag electrode is never replaced.

**Literature.** AgBiS2 quantum-dot cells with filamentary switching are reported [C-004], which makes the picture plausible without testing it here.

**Alternatives.** Ag from the electrode through PMMA, sulfur vacancies, Bi.

**Standard practice.** Species-sensitive evidence (P-7).

**Strongest reading.** Switching is consistent with a filament mechanism that Ag+ migration could supply.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2, 5
- **Would settle it:** Inert-electrode control and Ag profiling.
- **Summary:** Calculations show Ag can move; no experiment identifies Ag+ as the switching species.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
