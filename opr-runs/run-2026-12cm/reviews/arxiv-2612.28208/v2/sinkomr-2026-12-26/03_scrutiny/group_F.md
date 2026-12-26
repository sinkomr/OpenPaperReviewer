# Scrutiny, group F: Martensite, twins and stability

### F-01: Md30 values

**Check.** Recomputed −47.45 and −103.73 °C. The equation matches the abstract of Nohara et al. [C-002]. No regression uncertainty or calibration range is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the stated regression, which matches the source abstract.

### F-02: 316plus barely transforms; 316L does

**Claim (verbatim).** "much more BCC/BCT phase was detected in the fractured 316L, especially in areas close to the fracture. Those newly generated BCC/BCT phases should be α′ -martensite formed by phase transformation." (§3.3, p.8)

**Internal evidence.** Ferritescope 11.3 vs 0.96 wt% at the fracture and EBSD 6.5 vs 0.4 % at 1.5 mm, both far above the sheet values 0.408 and 0.255. The 1.7 factor is for α′ [C-010], so applying it to the sheets' δ-ferrite overstates that by the same factor, which is immaterial here. No uncertainties are given.

**Literature.** [C-010] confirms the factor, for 301LN and 304.

**Alternatives.** δ-ferrite cannot increase on deformation.

**Standard practice.** Magnetic and diffraction methods together are good practice.

**Strongest reading.** 316L formed much more α′ than 316plus.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Table 1; Fig. 9
- **Summary:** Two methods agree on roughly ten times more α′ in 316L.

### F-03: α′ within twins

**Check.** Figs. 8c and 9a,b show BCC/BCT inside and between twin traces; the detail panel is from the uncharged specimen only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the maps shown.

### F-04: Transformation during uniform strain

**Check.** 1.88/0.408 = 4.6 and 2.23/0.408 = 5.5; charged and uncharged agree at 15–20 mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Uncharged and charged readings agree and exceed the sheet value.

### F-05: Hydrogen accelerates transformation

**Claim (verbatim).** "Hydrogen ingress further reduces the SFE of the matrix [64], thereby accelerating the formation of α′ -martensite. Consistent with this, more BCC/BCT phase was observed in the hydrogen-charged 316L samples" (§3.3, p.10)

**Internal evidence.** EBSD gives 9.6 vs 6.5 % from one field each. Ferritescope gives 16.2 vs 11.3 wt% at the fracture. Calculation: with the charged layer about 6 % of the section, a 4.9 wt% rise of the average would need about 80 extra percentage points inside the layer, on top of what strain produces there. So the difference most likely reflects specimen, position or probe variation. The 15–20 mm readings do not differ.

**Literature.** [64] (Pontini and Hermida, hydrogen lowering SFE in 304) was not opened.

**Alternatives.** Differences in local strain or field choice; probe geometry at the necked tip.

**Standard practice.** Several fields, strain-matched, with scatter (P-14).

**Strongest reading.** The charged 316L specimens measured here read higher near the fracture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 9; Supp. Table 1; §2.2
- **Would settle it:** Strain-matched α′ profiles through the thickness, charged and uncharged, several specimens.
- **Summary:** One field per condition, and the volume-averaged difference is far too large for a thin charged layer.

### F-06: SFE cannot explain difference

**Claim (verbatim).** "The stacking fault energies estimated here, 18.3 mJ/m2 for 316plus and 17.3 mJ/m2 for 316L, are too close to explain the difference." (Conclusion 5)

**Internal evidence.** Eq. 9 recomputes to 18.3 and 17.3. The Schramm–Reed correlation the paper cites gives about 23 and 39 mJ/m² (316plus, 316L) by the usual form, which is recalled and not opened [C-019]; the paper itself says that correlation puts 316plus lower.

**Literature.** The correlation sources were not opened.

**Alternatives.** The paper's second argument, that a lower SFE would favour more twinning in 316plus, against what is seen, is the stronger one.

**Standard practice.** Correlations carry large uncertainty.

**Strongest reading.** The SFE estimates do not give a clear explanation in either direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §3.3, Eq. 9
- **Would settle it:** Measured SFE (weak-beam TEM or XRD) for both sheets.
- **Summary:** True of the chosen correlation; another the paper cites separates the steels widely.

### F-07: One tenth per twin length

**Check.** From Fig. 9e, 1.20/1.93 ≈ 0.62 and 0.4/6.5 ≈ 0.06, giving about 0.1; one field per condition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic holds for the fields measured.

### F-08: Why 316plus transforms less

**Claim (verbatim).** "The austenite of 316plus transforms less mainly because its driving force for α′ -martensite formation is lower, as its Md30 temperature of −104 °C against −47 °C for 316L shows" (Conclusion 5)

**Internal evidence.** Md30 orders the two steels as observed. Grain size enters it only slightly; nitrogen short-range order and planar slip, which the paper raises, are not separated.

**Literature.** The abstract of [C-002] supports the regression, not a thermodynamic driving force.

**Alternatives.** Changes in deformation substructure with nitrogen.

**Standard practice.** A thermodynamic calculation of the chemical driving force would support the word 'mainly'.

**Strongest reading.** The composition difference predicts the higher stability that is observed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.3; C-002
- **Would settle it:** CALPHAD driving forces and SFE measurements for both compositions.
- **Summary:** Md30 is a composition regression that predicts the difference; it does not measure a driving force or exclude other causes.

## Group F summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
