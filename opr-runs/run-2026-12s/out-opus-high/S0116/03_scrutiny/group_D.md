# Group D: trARPES, band gap and carrier dynamics

Passages re-read: Sec. II (trARPES settings), Sec. III p. 4; Fig. 3 (400-dpi crop of all panels and legends). In Fig. 3 the legend labels blue "E1" and black "E2", but the blue bracket sits at E2 (≈0.55–0.65 eV), the black bracket at E1 (≈0–0.1 eV), and the text calls the faster trace E1 "in black"; below, blue is taken as E2 and black as E1, following the brackets and the text.

### D-01: two excited regions, E1 above EF and E2 in the conduction band

**Check.** Fig. 3a, b, e, f each show two red regions, at ≈0–0.1 eV and ≈0.5–0.7 eV above EF, as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both regions are visible in all four maps.

### D-02: thermalization within 150 fs; CBM at 0.55 and 0.5 eV

**Claim (verbatim).** "the excited electron population rapidly thermalises within ≈ 150 fs via electron-electron intraband scattering, reaching the minimum of the conduction band (CBM) at 0.55 eV and 0.5 eV binding energy in the FM and the AFM sample, respectively." (p. 4)

**Internal evidence.** The CBM energies agree with the labels in Fig. 3a, e (0.55, 0.49 eV); they lie above EF, so "binding energy" is the wrong term. No rise time is fitted. In Fig. 3c the E2 (blue) trace peaks at ≈0.5 ± 0.1 ps and in Fig. 3g at ≈0.45 ± 0.1 ps, while the time resolution is ≈100 fs, so the population reaches the CBM over ≈0.4–0.5 ps, not within 150 fs. The mechanism (electron–electron scattering) is asserted.

**Literature.** None cited.

**Alternatives.** Cascade by phonon emission over several hundred femtoseconds.

**Standard practice.** Fit the rise of the E2 signal with the instrument response.

**Strongest reading.** The CBM lies 0.55 eV (FM) and 0.49 eV (AFM) above EF, and electrons reach it within ≈0.5 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, c, e, g
- **Would settle it:** a fitted rise time of the E2 population.
- **Summary:** CBM energies match the figure; the 150 fs time is not extracted and the E2 traces peak near 0.5 ps.

### D-03: recombination on ≈2.4 ps in both as-grown samples

**Check.** The E2 fits give 2.35 ± 0.06 ps (FM, Fig. 3c) and 2.4 ± 0.2 ps (AFM, Fig. 3g), matching "≈ 2.4 ps, similar for the two cases". The label "phonon-assisted recombination" is asserted, not tested, which does not affect the time scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fitted E2 decay times match the stated value in both samples.

### D-04: faster E1 decay because E1 is near the valence states

**Claim (verbatim).** "The faster relaxation from the E1 state (in black) compared to E2 is consistent with its proximity to the valence states, facilitating the recombination with the photoexcited holes close to EF ." (p. 4)

**Internal evidence.** E1 decays in 0.57–0.97 ps and E2 in 2.35–3.10 ps, so E1 is faster. But by the paper's own account E1 lies "right above the EF … where the valence band crossing was previously observed" (D-01): in this p-type sample E1 is inside the valence band, and electrons there can relax by intraband scattering towards EF without crossing a gap. The figure legend mislabels the traces (see the note at the top).

**Literature.** None cited.

**Alternatives.** Intraband cooling within the metallic valence band.

**Standard practice.** Compare with the hole dynamics below EF; the magenta VB traces have large uncertainties (1.4 ± 0.9 ps, 2.3 ± 1.7 ps).

**Strongest reading.** E1 decays several times faster than E2, as expected for a state in a band that crosses EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, g; paper: p. 4 (D-01 sentence)
- **Would settle it:** fluence-dependent E1 decay times, or a model separating intraband cooling from interband recombination.
- **Summary:** The faster E1 decay is shown, but intraband relaxation in the valence band explains it as well as recombination.

### D-05: band gap 0.554 and 0.487 eV, defined as E2 − E1

**Claim (verbatim).** "The size of the band gap, defined here as the energy separation between E1 and E2 , is 0.554 eV for the FM and 0.487 eV for the AFM samples, respectively." (p. 4)

**Internal evidence.** The figure labels give 0.55 and 0.49 eV, consistent. No uncertainty or extraction method is given (P-3, P-10); values to 1 meV from 100 meV resolution data need one. E1 sits at ≈EF in a sample whose valence band crosses EF, so E2 − E1 is close to the CBM energy above EF. If the VBM lies δ above EF, the true gap is (E2 − E1) − δ, with δ set by the hole density (Group C estimate: δ ≈ 0.07–0.33 eV over p = 3×10^19–3×10^20 cm⁻³ for m* = 0.5 m0).

**Literature.** See D-06.

**Alternatives.** A surface photovoltage, which shifts band positions transiently [C-009], could also shift E1 and E2.

**Standard practice.** Give the fit, the uncertainty and the VBM position.

**Strongest reading.** The E2–E1 separations are ≈0.55 and ≈0.49 eV; they equal the gap only if E1 marks the VBM.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, e; paper: Sec. II (100 meV resolution); C-009
- **Would settle it:** the VBM position relative to EF from static ARPES, and uncertainties on E1 and E2.
- **Summary:** The separations match the figure but carry no uncertainty and include the VBM–EF offset.

### D-06: consistent with Xi et al.

**Check.** [35] could not be opened; only its record was checked [C-006]. The comparison cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** the gap values reported in [35].
- **Summary:** The comparison source was not accessible in this run.

### D-07: 100 meV difference between FM and AFM gaps

**Claim (verbatim).** "The 100 meV difference in the gap size of the FM and the AFM samples" (p. 4)

**Internal evidence.** From the paper's own values, 0.554 − 0.487 = 0.067 eV; from the figure labels, 0.55 − 0.49 = 0.06 eV. The text's 100 meV disagrees by ≈35 meV, more than the rounding of either set.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** The difference is ≈67 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 (0.554 and 0.487 eV); paper: Fig. 3a, e labels
- **Would settle it:** correction of the number in the text.
- **Summary:** The paper's own values give a 67 meV difference, not 100 meV.

### D-08: the gap difference reflects Mn content and antisite density

**Claim (verbatim).** "The 100 meV difference in the gap size of the FM and the AFM samples reflects the difference in Mn content and, consequently, the concentration of antisite defects [10]." (p. 4)

**Internal evidence.** Two samples, one measurement each. Because E2 − E1 includes the VBM–EF offset (D-05), a difference in hole density between the samples changes it even at equal gap.

**Literature.** [10] not opened [C-005].

**Alternatives.** Different hole density; different surface photovoltage [C-009]; sample-to-sample variation.

**Standard practice.** Several compositions, or the static VBM positions (P-20).

**Strongest reading.** The two samples differ in composition and in E2 − E1 by ≈67 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 3a, e; C-005; C-009
- **Would settle it:** static VBM positions of both samples, giving the true gaps.
- **Summary:** Two samples cannot separate composition from hole density or photovoltage effects on E2 − E1.

### D-09: dynamics unchanged in FM, 1 ps slower in AFM

**Claim (verbatim).** "Regarding the effect of H+ intake, the recombination dynamics remain unchanged in the FM sample, while they become slower by 1 ps in the AFM sample (Figs. 3d and h)." (p. 4)

**Internal evidence.** Recomputed from the printed fits (uncertainties added in quadrature). E2: FM 2.35 ± 0.06 → 2.6 ± 0.1 ps, Δ = 0.25 ± 0.12 ps (+11 %, ≈2σ); AFM 2.4 ± 0.2 → 3.10 ± 0.05 ps, Δ = 0.70 ± 0.21 ps (+29 %). So FM is not clearly unchanged and AFM is slower by 0.7 ps, not 1 ps. E1: FM 0.57 ± 0.02 → 0.97 ± 0.05 ps, Δ = 0.40 ± 0.05 ps (+70 %); AFM 0.83 ± 0.07 → 0.86 ± 0.03 ps, unchanged; this opposite pattern is not mentioned. The hydrogenated samples were measured at 20 µJ/cm² (p. 2); the fluence for the as-grown ones is not stated (P-7).

**Literature.** Decay times in trARPES depend on excitation density and on photovoltage effects [C-009].

**Alternatives.** A fluence difference between as-grown and hydrogenated measurements; sample-to-sample variation (n = 1).

**Standard practice.** Equal fluence, or a fluence series, for every sample compared (P-25).

**Strongest reading.** The E2 decay lengthens by 0.7 ± 0.2 ps in AFM and by 0.25 ± 0.12 ps in FM; the E1 decay lengthens by 0.40 ± 0.05 ps in FM only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d, g, h; paper: Sec. II (fluence); C-009
- **Would settle it:** as-grown and hydrogenated samples measured at the same stated fluence.
- **Summary:** The fits give +0.25 ps (FM) and +0.7 ps (AFM), not "unchanged" and "1 ps"; the E1 change in FM is not discussed.

### D-10: healed defects mean slower decay

**Claim (verbatim).** "For surface excited electrons, defects are primarily elastic scattering centers and hence they contribute to increasing the scattering rate (faster decay time). Considering that hydrogen heals intrinsic defects in MST, it is expected to decrease their total concentration and therefore intensify the presence of hot electrons at the conduction band minimum." (p. 4)

**Internal evidence.** An argument. Elastic scattering changes momentum, not energy, so it does not by itself shorten the population lifetime at the CBM; the mechanism that would is defect-assisted recombination. No measurement relates decay time to defect density, and "hydrogen heals intrinsic defects" is what the paper sets out to show (G-09).

**Literature.** None cited.

**Alternatives.** Changed hole density altering recombination rates; fluence difference (D-09).

**Standard practice.** A series of hydrogenation doses showing decay time following dose.

**Strongest reading.** Slower CB decay after hydrogenation is compatible with fewer recombination centres.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-09, G-09
- **Basis:** paper: p. 4
- **Would settle it:** decay times measured against hydrogenation time on one composition.
- **Summary:** The argument conflates elastic scattering with population decay and assumes the defect healing it is meant to support.

### D-11: the effect should be larger in AFM, as observed

**Claim (verbatim).** "Assuming also that the HCl dosing time is sufficient to reach saturation, the effect in AFM should be substantially larger than in FM, as it is indeed observed." (p. 4)

**Internal evidence.** No reason is given why saturation would make the AFM effect larger. The AFM sample was immersed for 93 h and the FM sample for 46 h (A-01), so a larger effect in AFM is also what a larger dose would give. For E1 the observed effect is larger in FM (D-09).

**Literature.** None.

**Alternatives.** Dose difference; fluence; sample variation.

**Standard practice.** Equal dosing times, or a dose series, for both compositions (P-7).

**Strongest reading.** The E2 decay changed more in the AFM sample, which was also dosed twice as long.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-09
- **Basis:** paper: Sec. II (46 h vs 93 h); paper: Fig. 3
- **Would settle it:** both compositions hydrogenated for the same time.
- **Summary:** No argument is given for the prediction, and the longer AFM dosing explains the observation equally.

### D-12: gap reduced by ≈30 meV in both cases

**Claim (verbatim).** "Regarding the gap size, a reduce by ≈ 30 meV is observed upon hydrogenation in both cases, though this effect remains subtle." (p. 4)

**Internal evidence.** Labels: FM 0.55 → 0.53 eV (−20 meV), AFM 0.49 → 0.46 eV (−30 meV); no uncertainties, at 100 meV resolution. Since E2 − E1 includes the VBM–EF offset (D-05), electron doping by hydrogen, which reduces the hole density [C-001], lowers it at fixed gap; the Group C estimate gives 5–75 meV for a 20 % hole drop. The reduction may therefore be the chemical-potential shift that C-01 does not detect, not a gap change.

**Literature.** [C-001]; photovoltage shifts [C-009].

**Alternatives.** Chemical-potential shift; surface photovoltage difference at different fluences.

**Standard practice.** Uncertainties and the static VBM position (P-3, P-25).

**Strongest reading.** E2 − E1 decreases by 20–30 meV in single measurements, by an unknown margin over its uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, b, e, f labels; C-001; C-009
- **Would settle it:** uncertainties on E2 − E1 and static VBM positions before and after hydrogenation.
- **Summary:** A 20–30 meV decrease is reported without uncertainty and may be a chemical-potential shift.

### D-13: band gap and picosecond dynamics change only slightly (abstract)

**Claim (verbatim).** "While the band gap and picosecond carrier dynamics show only minor changes upon hydrogenation" (Abstract)

**Internal evidence.** Absolute changes are small: E2 − E1 by 20–30 meV (D-12), CB decay by 0.25 and 0.7 ps (D-09). But the AFM CB decay rises by 29 % and the FM E1 decay by 70 %, which are not minor in relative terms; the "band gap" is E2 − E1, which mixes gap and chemical potential (D-05); and the as-grown fluence is not stated, so the comparison is not shown to be at equal excitation.

**Literature.** [C-009].

**Alternatives.** As under D-09 and D-12.

**Standard practice.** Equal fluence and uncertainties on every compared quantity (P-21, P-25).

**Strongest reading.** In single measurements, E2 − E1 changes by ≤30 meV and the CB decay time by ≤0.7 ps on hydrogenation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05, D-09
- **Basis:** paper: Fig. 3; paper: Sec. II (fluence); C-009
- **Would settle it:** all four samples measured at one stated fluence, with uncertainties on E2 − E1 and the static VBM position.
- **Summary:** Changes are small in absolute size but up to 30–70 % in decay time, and "band gap" here includes the chemical potential.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05, D-09 (D-13), D-12 (C-01 reading)
- Registry changes made in this phase: none
