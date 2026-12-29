# Group A: Samples, fabrication and characterisation

### A-01: Growth of the two film classes

**Check.** Thickness, patterning and pressures agree between Results, Methods and Table 1. The 'about half' oxygen pressure follows from 1.38–1.48 against 3.0–3.4 ×10⁻⁵ Torr (ratio 0.41–0.49), with the stated 15% cross-calibration uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods, Film growth
- **Summary:** Procedure stated and consistent across sections.

### A-02: Same deposition and patterning step

**Claim (verbatim).** "Each wafer carried Hall bars and resonator chips from the same deposition and the same patterning step." (Results p.3; Methods p.11)

**Internal evidence.** Asserted. Methods (p.12) says each resonator chip has an *aluminum* feedline and ground plane beside grAl resonators, but no Al deposition or patterning is described. Supplementary Note 2 gives a feedline 11.1–11.2 µm wide with 4.4–5.2 µm gaps (drawn 10 and 6 µm) for the chips, and Supplementary Fig. 3(d) shows 5.09 and 5.21 µm gaps on etched sample F. Wet etching narrows metal and widens gaps (strip 5 → 2.6–3.2 µm), so a feedline defined by that etch would have gaps near 8 µm (6 + 2×0.9). A separately lifted-off Al layer explains all the numbers: ground-to-strip gap 30 + 0.9 − 0.55 ≈ 30.4 µm (etched, measured 29.6–31.9).

**Literature.** No cited source bears on this process. Rotzinger et al. report that a 110 °C, 50 s resist cure did not change R_n of their sputtered films much [C-004], and that longer annealing does change it.

**Alternatives.** An extra lithography on the resonator chips (bakes, ashing, etchant) that the Hall bars did not see could shift the local sheet resistance. Nothing in the paper excludes this; the 8% agreement limits its size.

**Standard practice.** A transport–microwave comparison states the full process seen by both structures (P-23).

**Reply from the paper.** The sentence concerns the grAl film: Hall bars and resonator strips share its deposition and patterning, and the aluminum is a separate component. That does not say whether the extra aluminum steps touched the grAl.

**Strongest reading.** Both structures use grAl from one deposition. Whether all later steps were shared is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Resonators; Supplementary Note 2; Supplementary Fig. 3(d)
- **Would settle it:** A process flow giving the order of the Al and grAl layers and every thermal and etch step for Hall bars and resonator chips.
- **Summary:** The grAl may be common, but an undescribed Al feedline and ground-plane layer is implied.

### A-03: Grain size

**Claim (verbatim).** "mean grain sizes of 2.9 nm for sample C and 2.8 nm for a low-resistivity cooled film, consistent with the 2–3 nm reported for the two growth classes" (Results p.3; Supplementary Note 1)

**Internal evidence.** Histograms give 2.91 nm (n = 15, SD 1.44, so SE ≈ 0.37 nm) and 2.78 nm (n = 401, SD 1.35, SE ≈ 0.07 nm). The cooled film imaged (150 nm, T_c 3.02 K, ≈270 µΩ cm) is not one of D–F.

**Literature.** Deshpande et al. give about 3 nm for room-temperature and about 2 nm for liquid-nitrogen-cooled films [C-010]. The room-temperature value agrees; the cooled one does not show the smaller grains.

**Alternatives.** A 1 nm segmentation cut-off (no grains below 1 nm in either histogram) raises the mean.

**Standard practice.** Grain size for the films that carry the data (D–F) would be needed to speak for them.

**Reply from the paper.** Both means lie inside the quoted range of 2–3 nm (p.3). The range spans two classes, and the cooled value sits at the room-temperature end of it.

**Strongest reading.** Both imaged films have mean grain size near 3 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Fig. 1; C-010
- **Would settle it:** Grain-size analysis of one of D–F, with the segmentation threshold varied.
- **Summary:** The cooled film shows 2.8 nm where the cited cooled-growth value is about 2 nm; C rests on 15 grains.

### A-04: TEM line scans

**Claim (verbatim).** "surface oxide of about 5 nm, no resolvable oxide at the silicon interface, and, for a 150 nm cooled film, a composition that is uniform through the thickness" (Methods p.11)

**Internal evidence.** In Supplementary Fig. 2(b) the O trace rises to about 2.8 counts at the Si interface (≈61 nm) against 1.9–2.0 in the film, while Al is only about 3 of its 6.3 counts there. Sample C, Fig. 2(a), shows no such peak; its surface O maximum is clear. The top-surface O feature in (b) is weak (≈2.2 against 1.9).

**Literature.** No outside source needed.

**Alternatives.** An edge effect of the EDS quantification or a native silicon oxide; the paper discusses neither.

**Standard practice.** Show the quantified O/Al ratio across the interfaces.

**Strongest reading.** No interface oxide is resolved in sample C; the bulk of the cooled film is nearly uniform.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Fig. 2(b)
- **Would settle it:** High-resolution imaging or quantified EDS at the cooled film's substrate interface.
- **Summary:** The cooled film's oxygen trace peaks at the silicon interface.

### A-05: Pressure does not order resistivity

**Claim (verbatim).** "among the cooled films the recorded pressure does not order the resistivity" (Methods p.11)

**Internal evidence.** Methods lists 6.6, 6.9 and 7.1 ×10⁻⁶ Torr for D, E, F; Table 1 lists ρ = 24 140, 16 920, 4 932 µΩ cm. Resistivity falls monotonically as pressure rises. In A–C it rises with pressure (3.0, 3.3, 3.4 ×10⁻⁵ Torr; 1 235, 2 408, 11 430).

**Literature.** No outside source needed. More oxygen normally raises the resistivity of grAl, so the inverse order is unexpected.

**Alternatives.** The pressure reading may not track the oxygen flux at the substrate (an uncontrolled rate or gettering), or two entries may be interchanged.

**Standard practice.** Three points cannot establish a trend; the statement should say the order is opposite to the expected one.

**Reply from the paper.** 'Order' may be meant as 'order in the expected direction', and the three readings differ by only 7%, less than the 15% uncertainty of the gauge conversion (p.11). The conversion factor is common to the three readings, so it does not reverse their order, and the sentence as written does not say which direction is meant.

**Strongest reading.** Within 8% pressure differences, the pressure does not explain a fivefold resistivity change in the expected direction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p.11; Table 1
- **Would settle it:** Confirm the D–F pressure log and state the deposition rates.
- **Summary:** The three listed pressures order the three resistivities exactly, inversely.

### A-06: Effect of using design dimensions

**Check.** Recomputed for D: w/5 = 0.512, C′ ratio (conformal map, gap 30 µm) 0.862, so L_mw scales by 0.594; L_tr scales by 0.78; 1.046 × 0.78/0.594 = 1.37, matching the paper. The same method gives 8.6% as the largest deviation for the other four films ('within 9%').

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 3(b)
- **Summary:** Recomputed: D gives 1.37 with design widths.

### A-07: Squares in etched strips

**Check.** 5/3.18 = 1.57; 5/2.56 = 1.95.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** 5/3.18 = 1.57 and 5/2.56 = 1.95.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
