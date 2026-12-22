# Group E: Forward chain: molecular dynamics

### E-01: Topological transition near x ≈ 1.7

**Claim (verbatim).** "stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes" (Sec. II C, p. 14, Fig. 8b)

**Internal evidence.** The evidence is the Si-Si to Si-O bond ratio. Its contours at low flux ratio cross 0.1, 0.2, … 0.9 at x ≈ 1.69, 1.56, 1.45, 1.36, 1.28, 1.20, 1.14, 1.09, 1.04 (± 0.01). The value 1.7 is where the first drawn contour, 0.1, lies. The range from 1.7 to 2.0 is one colour, so the figure cannot show whether anything changes there.

Bond counting gives a smooth curve. With every Si four-fold and every O two-fold, the ratio is (2 − x)/(2x). It equals 0.1 at x = 1.67, close to the "transition", with no singular point. In the authors' favour, the simulated ratio then grows faster than this: it reaches 0.5 at x = 1.28, where counting gives 0.28. The steeper growth starts somewhere near or above 1.7, but the figure shows no break.

The vacancy map (Fig. 8a) rises quickly from x = 2 to about 1.6 and then flattens, and below 1.7 the stress stops growing with ion flux (SI pp. S6–S7). These are changes of behaviour, but gradual ones.

**Literature.** Photoemission on sputtered SiOx found bonding units "essentially in agreement with the random-bonding model", with some phase separation at intermediate x [C-005]. That supports a gradual change.

**Alternatives.** The apparent boundary at 1.7 may come from the contour level.

**Standard practice.** Plot the ratio as curves, or show a derivative or a ring or coordination statistic that changes slope (P-5, P-20). The maps were also Gaussian-smoothed over Δx = 0.1.

**Strongest reading.** Near SiO2 there are few Si-Si bonds; their share grows, without a visible break, with oxygen deficiency, while vacancy density levels off and stress stops growing with ion flux. A gradual crossover between two kinds of response is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a, 8b; paper: SI pp. S6–S7; C-005
- **Would settle it:** the bond ratio and vacancy density plotted against x with replicate MD samples, compared with the random-bonding value
- **Summary:** A gradual crossover is shown, not a transition at 1.7: that value is where the 0.1 contour falls, which simple bond counting puts at 1.67.

### E-02: Density trend against experiment

**Claim (verbatim).** "mass density becomes increasingly governed by composition itself, consistent with experimentally observed reductions in density and increasing open volume with increasing oxygen deficiency" (Sec. II C, p. 15, Fig. 8c)

**Internal evidence.** Fig. 8c shows the opposite trend. At low flux ratio the density is 2.20–2.22 g cm⁻³ at x = 1.7, 2.30–2.32 at 1.25 and 2.35–2.40 at 1.0. At ratio 0.1 it reaches 2.43–2.45 at x = 1.0. At ratio 1 it rises only from 2.28–2.30 to 2.33–2.35 between x = 1.7 and 1.27. The SI agrees with the figure: "The reduced oxygen content together with the increasing mass density" gives smaller cells (SI p. S5). So the simulated density rises by about 7–8 % at low flux ratio with oxygen deficiency, where the text says experiment sees it fall.

Table S1 of the same paper lists 2200 kg m⁻³ for a-SiO2 and 2130 for SiO, a 3 % fall.

**Literature.** The abstract of ref. [40] reports that open volume in as-deposited films is "positively correlated with oxygen deficiency" [C-004]. It supports the open-volume part of the sentence, and so disagrees with the simulation. Those films were made by plasma-enhanced chemical vapour deposition, and the abstract gives no densities.

**Alternatives.** The simulated cells were made by removing O atoms and relaxing at 1500 K, which lets the network close up; deposited films may keep open volume. That would explain the difference, and it would mean that the MD structures do not represent the deposited films in this range.

**Standard practice.** Check the potential against density across the whole range used (P-20).

**Strongest reading.** Below x ≈ 1.7 the simulated density depends mainly on composition. Its direction is opposite to the experiment cited.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8c; paper: SI p. S5; paper: Table S1; C-004
- **Would settle it:** measured density of the sputtered films at x ≈ 1.25 and 1.7, compared with cells made by deposition instead of oxygen removal
- **Summary:** Fig. 8c and the SI show density rising as oxygen is removed, the opposite of the experimental trend the text says it is consistent with.

### E-03: SiO2-like density and stress within reported ranges

**Claim (verbatim).** "remain within experimentally reported ranges for ion-assisted sputtered silica" (Sec. II C, p. 15)

**Internal evidence.** The simulated density for x ≥ 1.7 is 2.20–2.30 g cm⁻³, inside the quoted 1.91–2.38. The simulated stress reaches −456 MPa; the quoted ranges end at −440 and −300 MPa. So the largest value lies about 4 % outside the wider range. The SI also gives stress deviations of up to 167 % on further equilibration (p. S10).

**Literature.** The quoted ranges could not be checked: ref. [38] was reached only as a record [C-010], and the abstract of ref. [39] gives no stress values [C-009].

**Alternatives.** Not needed.

**Standard practice.** Fine as a plausibility check.

**Strongest reading.** Density is within the quoted range, and stress is within it except at its extreme.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C, p. 15; paper: Fig. 8c; C-010; C-009
- **Would settle it:** the source ranges, and the stress maximum with its uncertainty
- **Summary:** Density fits the quoted range; the largest stress, −456 MPa, lies slightly outside the quoted −440 MPa limit.

### E-04: Defect densities one decade apart

**Claim (verbatim).** "occupy systematically distinct density scales, approximately separated by one order of magnitude each" (Sec. II C, pp. 13–14, Fig. 8a)

**Internal evidence.** Read from Fig. 8a (nm⁻³). At x = 1.7, ratio ≈ 1: dangling bonds 9–11, NBO 2.1–2.5, VO 0.6–0.7, so factors of about 4 and 3.5. At x = 1.25, ratio 0.01: 5.9–7.2, 1.4–1.7, 0.32–0.39, factors of about 4 and 4. At x = 2.0, ratio ≈ 1: 5.9–7.2, 3.9–4.8, 0.21–0.26, factors of 1.5 and 18. The order is as stated; the spacing is nearer half a decade over most of the map.

**Literature.** Not needed.

**Alternatives.** Not needed.

**Standard practice.** Quote ranges (P-5).

**Strongest reading.** Dangling bonds outnumber NBO, which outnumber VO, typically by a factor of about 4 each.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Would settle it:** the tabulated densities
- **Summary:** The order holds, but the typical spacing read from Fig. 8a is a factor of about 4, not 10.

### E-05: Cross-scale consistency of the vacancy density

**Claim (verbatim).** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency" (Sec. II C, p. 14)

**Internal evidence.** The overall ranges do overlap: 0.04–0.9 nm⁻³ in Fig. 8a and about 0.07–1.1 in Fig. 6b. But an overlap over all compositions and fluxes is weak evidence. The two maps can be compared position by position, using Fig. 7:

- Wafer centre (x ≈ 1.7, ratio ≈ 1): MD 0.60–0.73; reconstruction 0.09–0.14. MD is about 5 to 7 times higher.
- Wafer edge (x ≈ 1.27): MD 0.48–0.89 depending on the ratio; reconstruction 0.91–1.11 (125 W) or 0.49–0.60 (200 W). These are similar.

The paper does not make this comparison. It also describes the reconstructed quantity as not a direct physical concentration (p. 26), in which case equal numbers would not be evidence of agreement.

**Literature.** The density scale of the reconstruction was chosen in ref. [32], not measured [C-001].

**Alternatives.** The overlap follows from choosing densities in a physically reasonable range.

**Standard practice.** Compare like with like at the same wafer position (P-7).

**Strongest reading.** The two approaches use vacancy densities within the same two decades and roughly agree near the wafer edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6b, 7, 8a; paper: Sec. V B, p. 26; C-001
- **Would settle it:** the MD vacancy density evaluated along the simulated radial path and overlaid on Fig. 6b
- **Summary:** The total ranges overlap, but at the wafer centre MD gives a vacancy density about five to seven times the reconstructed one; the paper does not compare by position.

### E-06: Physical origin of the reconstructed defect landscape

**Claim (verbatim).** "providing a physical origin for the reconstructed defect-state landscape" (Sec. IV, p. 18; Sec. II C, p. 15)

**Internal evidence.** The paper has everything needed to test this, and does not. Take x(r) and the Ar+ flux from Fig. 7 and read nVO from Fig. 8a. The ion-to-Si ratio is about 1 at the centre (p. 13). Its radial profile is not given, so two limits are used: a uniform Si flux, for which the ratio falls with the Ar+ flux to about 0.075 at the edge, and a Si flux that falls with the Ar+ flux, for which it stays at 1.

| | nVO at centre | nVO at edge | Edge/centre |
|---|---|---|---|
| Forward, ratio falls to 0.075 | 0.60–0.73 | 0.48–0.59 | 0.8 |
| Forward, ratio stays at 1 | 0.60–0.73 | 0.73–0.89 | 1.2 |
| Reconstructed, 125 W, 55 s (Fig. 6b) | 0.11–0.14 | 0.91–1.11 | 8 |
| Reconstructed, 200 W, 55 s (Fig. 6b) | 0.09–0.11 | 0.49–0.60 | 5 |

Densities in nm⁻³; ratios from band centres. The forward chain gives a nearly flat vacancy density; the reconstruction rises 5- to 8-fold. Dangling bonds (about 10 to 8–10 nm⁻³) and NBO (2.3 to 1.9–2.9) are nearly flat along the same path. MD used 35 eV throughout, while Fig. 7c gives 26 eV falling to 17 eV; lower energy at the edge would reduce the damage there further.

Sensitivity: if the ratio at the centre were 0.1 instead of 1, the centre value would be 0.32–0.39 and the edge at most 0.6–0.7 for a constant ratio, a rise of about 1.9. With the arithmetic average of C-03 the reconstructed rise is 2.0 to 3.2. The gap narrows only if both are changed. Power and time, the other axes of the landscape, were not simulated at all.

**Literature.** Not needed.

**Alternatives.** The landscape may reflect thickness or Cu gradients (D-04), or the assigned regime densities (C-06).

**Standard practice.** Overlay the forward prediction on the reconstruction (P-7).

**Strongest reading.** MD shows that Si-Si bonding increases smoothly through the composition range the plasma model predicts for the wafer. That is a separate result (E-01). None of the three MD defect densities reproduces the landscape. The authors can reply that the descriptor is broader than vacancies (p. 17), and that x drops below 1.7 near 15–20 mm, where the 125 W landscape starts to rise. The Si-Si to Si-O ratio does grow about 5-fold along the path, from 0.1 to 0.5. But the paper names no link between that ratio and the device-model state, and compares the two chains only through vacancies (p. 14). At 200 W the rise starts near 35 mm, and no simulation addresses that. The coincidence makes a structural origin plausible; it does not show it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 6b, 7, 8a; paper: Sec. II C, p. 13; paper: Sec. V C, p. 29
- **Would settle it:** plasma and MD runs at 125 and 200 W, with the ion-to-Si ratio and ion energy at each radius, overlaid on the reconstructed map
- **Summary:** Following the paper's own Fig. 7 through Fig. 8a gives a nearly flat vacancy density from centre to edge, against the 5- to 8-fold rise it is said to explain.

### E-07: Structural descriptors converged

**Check.** The SI gives mean deviations of 3.22 % (dangling bonds), 1.80 % (NBO), 19.18 % (VO), 0.01 % (Si-O), 1.92 % (Si-Si) and 0.09 % (density) after a further 100 ps, against up to 166.56 % for stress. The statement holds. Vacancy density, the quantity that matters most, is the least stable of the structural set. One vacancy in the cell is 0.02 nm⁻³, so values near 0.05 nm⁻³ rest on two or three defects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Structural deviations on further equilibration are 0.01–3 %, and 19 % for vacancies; stress changes far more, as the text says.

### E-08: Comparison with the transition near x ≈ 1.5

**Claim (verbatim).** "close to previously reported composition-driven transitions in the electronic and network characteristics of amorphous" (Sec. III, p. 16)

**Internal evidence.** Citation only.

**Literature.** The abstract of ref. [43] reports an abrupt 3.5 eV shift of the valence-band maximum at x = 1.5, tied to the disappearance of the Si-Si states at the band edge. That is an electronic transition linked to network connectivity. The bonding units themselves followed the random-bonding model [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Say that the source sees gradual bonding statistics and an abrupt band-edge change.

**Strongest reading.** An electronic transition at x = 1.5 is reported; it is near 1.7 but does not show a structural transition there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: Sec. III, p. 16
- **Would settle it:** the full text of ref. [43] for any structural discontinuity
- **Summary:** The source reports an abrupt electronic change at x = 1.5 but gradual, near-random bonding statistics.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-06
- Registry changes made in this phase: none
- Changed in Phase 7: E-01 confidence from High to Medium
