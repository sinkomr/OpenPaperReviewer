# Group E: optical transitions and crystal field

### E-01: 367 nm band-to-band feature

**Claim (verbatim).** "The peak in the UV region located at 367 nm (27248 cm-1) is present for both spinels, it is attributed to arise from the band-to-band transition and defects absorption within the host material" (3.6)

**Check.** Both spectra have a shoulder at 367 nm = 3.38 eV. That is below the paper's own 3.70 eV gap for x=0, so it cannot be band-to-band there. The Cr3+ 4T1g band also lies near 383 nm [C-002]. A defect or Cr-related origin is possible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, section 3.4; C-002
- **Would settle it:** PLE and reflectance of undoped ZnAl2O4.
- **Summary:** The shoulder exists, but its band-to-band origin conflicts with the quoted 3.70 eV gap.

### E-02: 532 nm Cr3+ band

**Claim (verbatim).** "The broad absorption band located at ~ 532 nm (green; 18797 cm-1) for the two spinels is attributed to the d-d transitions of Cr3+(3d3) ions occupying an Oh symmetry site." (3.6)

**Internal evidence.** Broad band near 530 nm in Fig. 10 and in the PLE, Fig. 11.

**Literature.** Cr3+ in ZnAl2O4 has its 4A2g → 4T2g band at 530 nm [C-002].

**Alternatives.** None competitive.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A broad band at the known Cr3+ position appears in absorption and excitation.

### E-03: PLE band positions

**Claim (verbatim).** "For spinel with x=0, the bands are located at 392 nm (25510 cm-1) and 532 nm (18797 cm-1)" (3.6)

**Internal evidence.** Fig. 11 labels these bands 405 and 530 nm (x=0), and 417 and 538 nm (x=0.001); the text gives 392/532 and 395/538. The plotted x=0.001 maximum is visibly near 417 nm, not 395. The text values enter Table 6 and the fit.

**Literature.** Cr-only ZnAl2O4 has bands at 383 and 530 nm [C-002].

**Alternatives.** Text positions obtained by peak decomposition; no decomposition is described. The text values could be the right ones and the labels wrong (the authors' earlier Cr-only study excites at 390 nm [C-003]), but the plotted x=0.001 curve itself peaks near 417 nm, not 395, so text and figure still disagree.

**Strongest reading.** Two broad bands near 400–420 and 530–540 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11, section 3.6
- **Would settle it:** The PLE data and the method used to locate the bands.
- **Summary:** Figure labels differ from the text by 13 nm and 22 nm for the higher-energy band used in the fit.

### E-04: Ho3+ 4f-4f peaks

**Claim (verbatim).** "appear several peaks at 426, 441, 474, 500 and 528 nm. These peaks are assigned to the 4f-4f transitions of Ho3+ ion" (3.7)

**Internal evidence.** The inset carrying these labels has the legend "x=0", the Ho-free sample (Fig. 10, second). Independently of the legend, the main x=0 curve shows the same small structures as the x=0.001 curve (about 425, 440, 478, 500, 513 nm). The conclusion's "distinct" and the text's "relatively intense and sharp" are not borne out: they are weak ripples on the Cr3+ band.

**Literature.** In a Ho3+ crystal the visible transitions are at about 454 (5G6+5F1, by far the strongest), 476 (5F2), 488 (5F3), 541 (5F4+5S2) and 647 nm (5F5) [C-001]. The paper's 500 and 528 nm are 12–13 nm from 5F3 and 5F4+5S2, its strongest candidate is assigned at 441 nm, and no 5F5 line is assigned. Host shifts of f-f lines are usually a few nm (recalled).

**Alternatives.** Features of the host, Cr3+, or the spectrometer and lamp (the deuterium source has emission lines near 486 and 656 nm, recalled; hypothesis) would appear in both samples, as observed. At 0.05 % Ho, weak f-f absorption would be very hard to see.

**Standard practice.** Difference against the Ho-free spectrum (P-18).

**Strongest reading.** Both samples show small structures on the Cr3+ spectrum; none is shown to be from Ho3+.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 10 (inset legend and main curves); C-001
- **Would settle it:** Baseline-matched x=0 and x=0.001 spectra, or Ho3+ emission under selective excitation.
- **Summary:** The features assigned to Ho3+ also occur in the Ho-free sample, and the inset showing them is labelled x=0.

### E-05: Dq slightly lower with Ho

**Claim (verbatim).** "The Dq value for ZnAl1.989Ho0.001Cr0.01O4 is slightly lower than the value for ZnAl1.99Cr0.01O4 (Table 4)." (3.6)

**Check.** Dq = E(4T2g)/10 = 1880 and 1858 cm⁻¹, from 532 and 538 nm, on bands tens of nm wide with no uncertainty. The absorption text gives 532 nm for both samples, and Fig. 11 labels 530 and 538. Dq ≈ 1.86–1.89 ×10³ cm⁻¹ stands; a 1 % difference is not shown to be significant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 10, 11, Table 4
- **Would settle it:** Replicate band positions with uncertainties.
- **Summary:** Dq values are reasonable; their 1 % difference is within unstated uncertainty.

### E-06: Racah B, C, α, ζ

**Claim (verbatim).** "From Dq and N parameters, the Racah B and C, the Trees correction α, and the spin-orbit coupling ζ parameters are determined using Equation 9 and are presented in Table 4." (3.6)

**Internal evidence.** Two observed energies per sample fix Dq and N; C, α and ζ are then tied to N by Eq. 9, not measured. For d³, B = (2ν1² + ν2² − 3ν1ν2)/(15ν2 − 27ν1). With the text's ν1 = 18797, ν2 = 25510 cm⁻¹: B = 650 cm⁻¹ (paper 649). With Fig. 11's 530 and 405 nm: B = 546; with 538 and 417 nm: B = 501 (paper 654).

**Literature.** Cr-only ZnAl2O4 PLE gives B ≈ 816 cm⁻¹ [C-002].

**Alternatives.** Different band positions give different B (above).

**Standard practice.** Uncertainties; independent C from a spin-forbidden line (P-19).

**Strongest reading.** Values that follow from the text's band positions under an assumed common reduction factor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 9, Fig. 11; C-002
- **Would settle it:** Consistent band positions plus a measured 2Eg energy to fix C.
- **Summary:** B depends on disputed band positions, and C, α and ζ are assumed, not determined.

### E-07: good agreement of theory and experiment

**Claim (verbatim).** "There is a good agreement between theoretical and experimental energy values." (3.6)

**Internal evidence.** Table 6 compares only the two levels used to set the two parameters, so agreement is built in. The untested level, 2Eg, is calculated at 13626–13761 (x=0) and 13720–13854 cm⁻¹, that is 722–734 nm. The paper monitors PLE at 688 nm = 14535 cm⁻¹.

**Literature.** The Cr3+ 2E level in ZnAl2O4 is at about 14550 cm⁻¹ [C-002], R lines near 687 nm [C-003].

**Alternatives.** None: the miss of 700–900 cm⁻¹ follows from forcing C/B = 4.50.

**Strongest reading.** The two fitted levels are reproduced.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 6, section 3.6; C-002; C-003
- **Would settle it:** Fit C to the measured R line and compare remaining levels.
- **Summary:** Agreement holds only for fitted levels; the predicted 2E level misses the known R line by 700–900 cm⁻¹.

### E-08: Ho changes Dq

**Claim (verbatim).** "The presence of Ho3+ lanthanide ions introduced a unique influence on the crystal field strength Dq." (3.6)

**Check.** The Dq difference is not shown to be significant (E-05), Ho incorporation is not shown (A-05), and at x = 0.001 with about 2 Al sites per formula unit only a few in a thousand Cr ions would have a Ho neighbour (6 neighbours × 0.0005 = 0.3 %). Those few cannot move the whole band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 4, section 3.6
- **Would settle it:** A Ho concentration series with replicates.
- **Summary:** About 0.3 % of Cr ions could neighbour Ho, too few to shift the band.

### E-09: h value means ionic bonding

**Claim (verbatim).** "This observation strongly suggests that the prevailing bonding between Cr3+ and its ligands leans predominantly towards an ionic character." (3.6)

**Internal evidence.** h = (B0−B)/(B0 k) is zero for an unreduced free-ion B and grows as B falls. The paper's p. 18 says the reduction of B is due to covalency. A "high" h therefore points to more covalency, the opposite of the conclusion.

**Literature.** A larger nephelauxetic effect (smaller B/B0) is read as greater metal-ligand covalency and delocalization in Cr(III) complexes [C-004].

**Alternatives.** None.

**Strongest reading.** B is reduced to about 0.71 B0 (subject to E-06), which indicates appreciable covalency.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 11, p. 18; C-004
- **Would settle it:** Reverse the conclusion.
- **Summary:** A larger h means more covalency, so the stated ionic conclusion is inverted.

### E-10: Tanabe-Sugano lines

**Claim (verbatim).** "The two vertical lines for Dq/B shown in Figure 13 represent the calculated energies values found for Cr3+" (3.6)

**Check.** Fig. 13 has one vertical line, at Dq/B = 2.62 ± 0.02. Table 5 gives 2.90 and 2.84.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13, Table 5
- **Would settle it:** Redraw with the Table 5 values.
- **Summary:** The figure shows one line at a value that matches neither sample.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
