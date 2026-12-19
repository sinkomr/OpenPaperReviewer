# Group E: Benchmarking against other dielectrics (Fig. 4)

### E-01: Larger ε goes with lower E_BD across material families

**Check.** Fig. 4a (300 dpi crop): SiO2 ε ≈ 3.9, E_BD ≈ 1.3–1.4 V/nm; hBN ε ≈ 3.5, E_BD ≈ 1.05–1.6; Al2O3 ε ≈ 8.5, E_BD ≈ 0.6–0.9; HfO2 ε ≈ 21, E_BD ≈ 0.3–0.47. The trade-off holds across these families. The cited basis, a relation between E_BD and ε from the bandgap–polarizability correlation, is McPherson et al. (C-008), which could not be opened. Note that within the LaOBr points ε and E_BD both depend on thickness, so their anti-correlation in Fig. 4a is the thickness effect of Groups C and D and not a material-family trade-off (see E-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trend across SiO2, Al2O3 and HfO2 is shown in Fig. 4a; the cited explanation was not opened.

### E-02: Al2O3 "ε ≈ 0.5"

**Check.** The text (p. 6) gives Al2O3 as "ε ≈ 0.5, EBD ≈ 0.6 − 0.9 V nm−1". Fig. 4a (p. 7) places the two Al2O3 squares at ε ≈ 8.5 (read at the log axis: between 5 and 10, 0.77 of a doubling above 5), with E_BD ≈ 0.6 and 0.9, which matches the stated E_BD range. The text value is a typographic error (ε ≈ 8.5 is the usual range for ALD Al2O3). A dielectric constant of 0.5 is also below 1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4a, p. 7, against text, p. 6
- **Would settle it:** correct the text to ε ≈ 8.5.
- **Summary:** Text value ε ≈ 0.5 for Al2O3 disagrees with Fig. 4a (≈ 8.5).

### E-03: Breakdown comparable to hBN with ε 2 to 3 times larger

**Internal evidence.** LaOBr devices in Fig. 4a (reading ±0.03 in E_BD, ±0.2 in ε; Phase 7 re-read agrees with the Phase 3 table). The three hBN triangles are at ε = 3.5 and E_BD = 1.58, 1.15 and 1.03 V/nm (mean 1.25). Ratios of the LaOBr devices to hBN's ε = 3.5 and to both comparators:

| ε_eff of LaOBr | 5.9–6.7 | 7.4–7.6 | 8.8 | 9.4–10.6 |
|---|---|---|---|---|
| ε / 3.5 | 1.7–1.9 | 2.1–2.2 | 2.5 | 2.7–3.0 |
| E_BD (V/nm) | 1.0–1.46 | 1.23–1.30 | 0.88 | 0.72 |
| E_BD / 1.25 (hBN mean) | 0.8–1.2 | 1.0 | 0.70 | 0.58 |
| E_BD / 1.03 (lowest hBN point) | 1.0–1.4 | 1.2–1.3 | 0.86 | 0.70 |

**Literature (Phase 7 correction).** The paper says the hBN points are taken from [32, 33] and gives no thickness. The three E_BD values coincide with those of Wang et al. for hBN of 4.6, 11.5 and 41.3 nm: 15.7 and 11.4 MV/cm average at 4.6 and 11.5 nm, and 10.4 MV/cm (E63.2%) at 41.3 nm [C-004]. This is my identification by value, not a statement of the paper. If it is right, the mean of 1.25 is dominated by hBN much thinner than the LaOBr devices (18–83 nm), and [C-004] states that "thicker nanosheets are found to have smaller EBD at zero normal stress", so the relevant comparator for 24–83 nm LaOBr is the 41 nm value, about 1.03 V/nm; hBN thicker than 41 nm was not measured there. Against it, a ratio of ε near 3 comes with E_BD about 0.7 times and ratios of 2.1–2.2 with 1.2–1.3 times. The p. 6 phrases "breakdown fields up to ≈ 1.5 V/nm" and "dielectric constants between approximately 6 and 11" are ranges from different devices. **Alternatives.** The LaOBr data are at 1.5 K in graphene/LaOBr/metal devices, the hBN data at room temperature in metal/hBN/metal islands in an SEM vacuum [C-004]; E definition (V/t) and the thickness basis differ in detail. **Reply the authors could make, and the re-rating (Phase 7).** "Comparable magnitude" (p. 6) is not a ratio of 1: against the thickness-matched hBN value every LaOBr device with ε_eff ≥ 7.4 has E_BD between 0.7 and 1.3 times hBN's, within the spread of the LaOBr devices themselves (1.0–1.46 at 18–35 nm). The Phase 3 reading, which used the mean of all hBN points, overstated the gap (0.55 times at ε near 3 instead of 0.7), and the review had not answered this. The claim as written holds within about ±30 %, so the verdict is changed to Supported; the conditions that differ between the data sets (temperature, electrodes, no hBN above 41 nm) remain as limits and keep the confidence at Medium. **Strongest reading.** At ε_eff = 1.7–3.0 times hBN's (ε = 3.5), LaOBr's E_BD is 0.7–1.4 times that of 41 nm hBN, at a different temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 7; C-004
- **Would settle it:** hBN E_BD and ε_eff measured on the same stack, temperature and E-definition as the LaOBr devices, at matched thicknesses up to 83 nm, with the hBN thicknesses stated in Fig. 4a.
- **Summary:** Against the thickness-matched hBN value, LaOBr's E_BD is 0.7–1.4 times hBN's at ε_eff 1.7–3.0 times larger.

### E-04: LaOBr exceeds hBN across the explored thickness range

**Check.** Fig. 4b: LaOBr ε×E_LC = 4.15–7.6 V/nm at 18–82 nm; hBN triangles 0.7–1.7 over 20–80 nm (the same range) and 2–4.2 at 3.5–6 nm. In the overlapping range the LaOBr values are 2.4 to 10 times the hBN values. The hBN devices are described by one sentence ("we fabricated devices using hBN as the gate dielectric and characterized following the same procedure"): no number, flake source, thickness method, area, temperature, E_LC definition or hBN E_BD is given (P-6, P-27). The hBN ε is an assumed literature band (2.1–3.2, labelled in the legend), whereas the LaOBr ε_eff is measured and includes the series layer; a like-for-like comparison would use ε_eff of hBN devices from the same capacitance method (the direction of this bias favours hBN: a bulk ε assigned to hBN is an upper bound for its ε_eff if hBN has a dead layer too, so the plotted gap is not inflated by it; Phase 7). The LaOBr data end at 18 nm, so "across the explored thickness range" applies from 18 nm up. Strongest reading: in the 18–83 nm overlap the plotted LaOBr values exceed the plotted hBN values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 7
- **Would settle it:** a Methods entry for the hBN devices and ε_eff measured for them.
- **Summary:** The plot shows LaOBr above hBN from 18 to 83 nm; the hBN data are undocumented and use an assumed ε.

### E-05: ε×E_LC as maximum induced charge density

**Check.** With ε_eff = C t/ε0 and E = V/t, ε_eff ε0 E_LC = C V_LC, which is the charge per area induced at the leakage onset. Numerically ε×E_LC = 5 V/nm corresponds to 5 × 0.0553 e nm⁻² = 0.28 e nm⁻², 2.8 × 10¹³ cm⁻²; LaOBr 4.15–7.6 V/nm gives 2.3–4.2 × 10¹³ cm⁻², hBN 0.7–1.7 gives 0.4–0.9 × 10¹³ cm⁻². The identity holds. "Before leakage becomes significant" is set by the undefined E_LC criterion (C-05), and the breakdown field is not part of it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ε_eff·ε0·E_LC equals the charge density at the leakage onset; the onset criterion is not defined.

### E-06: The advantage over hBN is confirmed

**Internal evidence.** Fig. 4b, as discussed under E-04, is thickness-matched. For design, the relevant quantity is the best charge density each material allows, because the thickness can be chosen. The best plotted hBN values are 4.3 (at ≈ 4 nm), 3.6 and 3.4 V/nm; the LaOBr median is 5.3 and its best 7.6 (single device). Best-to-best the LaOBr advantage is ≈ 1.3 (median) to 1.8 (best device) times, against 2.4–10 times thickness-matched. LaOBr has no ε value below 18 nm, where hBN's ε×E_LC is highest; the 11 nm device (E_LC = 1.06) has no ε. Together with the missing hBN documentation, the assumed hBN ε, and the 1.5 K data (E-04), the size of the advantage depends on the comparison. **Reply the authors could make (Phase 7 defence pass).** Fig. 4b is thickness-matched, the hBN devices were "characterized following the same procedure" (p. 7), LaOBr lies above hBN at every thickness from 18 to 83 nm, and the assumed hBN ε is generous to hBN (see E-04), so the direction of the conclusion does not depend on the undocumented details; even best to best LaOBr (median 5.3, best 7.6) exceeds hBN's best (4.3 at ≈ 4 nm) by 1.25–1.8 times. The review agrees on the direction and keeps the finding because the one sentence of description is all that stands behind the benchmark that the abstract's last result rests on: the hBN stack, temperature, thickness method, E_LC criterion and device count cannot be audited, so what is established is that the plotted LaOBr values exceed the plotted hBN values, not by how much. That is evidence the claim lacks (Major test), not a clarification. **Alternatives.** An advantage of a few tens of percent at best-to-best could be within device-to-device scatter (ε×E_LC for LaOBr spans 4.1–7.6 at similar thickness). **Strongest reading.** LaOBr devices of 18–83 nm reach ε×E_LC = 4.1–7.6 V/nm, above hBN devices of the same thickness (2.4–10 times) and above the best hBN devices shown (≈ 1.3–1.8 times); the hBN data are undocumented.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4b, p. 7
- **Would settle it:** documented hBN devices with ε_eff measured by the same method, and LaOBr devices below 18 nm.
- **Summary:** An advantage is shown, but its size (1.3–10 times) depends on the comparison and the hBN data are undocumented.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate (E-03 changed from Partially Supported/Major in Phase 7)
- Claims that other groups depend on: E-03, E-04, E-06
- Registry changes made in this phase: none
