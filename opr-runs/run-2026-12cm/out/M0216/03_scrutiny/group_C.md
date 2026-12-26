# Phase 3: Group C, Cap effect on buried 2DEG

### C-01: Mobility unaffected by cap

**Claim (verbatim).** "Despite the different Vsurf , the mobility curves nearly overlap over the entire density range investigated" (p. 6, Fig. 2c)

**Internal evidence.** Fig. 2c: A1 and A2 overlap over 0.7-5.3e11. A3 spans 0.95-2.3e11, where its channel forms; the text restricts the comparison to densities before that (p. 6). Digitising Fig. 2d, mu from sigma_xx for A3 agrees with A1 within about 7% from 0.97 to 2.2e11 (0.73 against 0.73e5 cm2/Vs at 1e11). In Fig. 2c the A1 points lie hidden under the others there. A2 is about 25% above both near 1e11.

**Literature.** The ref 21 preprint shows device-to-device scatter in this flow, mostly small [C-001].

**Alternatives.** One device per wafer; scatter of the size seen between A1 and A2 near onset cannot be assigned to the cap.

**Standard practice.** Several devices per wafer, as in Fig. 5b (P-15). (P-3, P-15)

**Strongest reading.** As written, for these three devices over their common range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-d
- **Summary:** The thick-cap A3 data match capless A1 over their common range; A2 differs modestly near onset. One device each.

### C-02: A 2-5 nm cap has no measurable effect

**Claim (verbatim).** "Although the presence of a residual crystalline Si cap (2-5 nm) has no measurable effect on the mobility or percolation density of the buried 2DEG at 1.5 K" (Abstract; Conclusions)

**Internal evidence.** Table 1 gives A2 < 2 nm and A3 < 5 nm, upper bounds rather than '2-5 nm'. The sigma_xx and mobility data of A3 agree with capless A1 over 0.97-2.3e11 (C-01). Fig. 2d nevertheless draws np at about 0.80e11 for A3 against 0.64 (A1) and 0.61 (A2). That gap comes from the fit window: with p = 1.31, refitting digitised points of A1 over A3's window (0.97-2.2e11) gives 0.76, against 0.77 for A3.

**Literature.** Ref 21 (preprint) fits this flow with one window up to 1.2e11 [C-001]; A3 has too few points there for the same treatment.

**Alternatives.** One device per wafer: an effect smaller than the A1-A2 difference near onset (about 25%) is not excluded.

**Standard practice.** Replicate devices, one stated fit window and an uncertainty that bounds the effect (P-15, P-17). (P-9, P-11, P-15, P-17)

**Strongest reading.** At 1.5 K, one device per cap condition shows no clear cap effect over the densities measured (A3 only to 2.3e11).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-d; Table 1; C-001
- **Would settle it:** Several devices per cap condition, all fitted with one window, with uncertainties.
- **Summary:** The raw data support no clear effect in one device each; the plotted A3 percolation density differs only because of its fit window.

### C-03: Equal interface defect densities

**Check.** With a common window the A1 and A3 percolation behaviour agrees (C-05), and A1 and A2 agree as fitted. One device per wafer bounds, but does not establish, equal defect densities, and the step from np to interface charge rests on C-04. The text says 'suggest'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** Consistent fits on several devices per wafer.
- **Summary:** The data show no difference among single devices; equality of interface defect densities is an indirect, hedged inference.

### C-04: np governed by remote charge

**Check.** Ref 31 studies Si MOSFETs [C-002], ref 32 is general theory [C-003], ref 33 is theory finding remote impurities limit mobility in Si/SiGe at low density [C-004].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004
- **Would settle it:** np against setback depth or dielectric in this material.
- **Summary:** The sources support the mechanism in general and in Si MOSFETs, not a measurement on these heterostructures.

### C-05: A1-A3 percolation densities called comparable

**Claim (verbatim).** "The extracted values are comparable for all three wafers and fall within the device-to-device variation previously reported for this heterostructure." (p. 6, Fig. 2d)

**Internal evidence.** No values are printed. The fit asymptotes in Fig. 2d (600 dpi, +/- 0.02) are A1 0.64, A2 0.61, A3 0.80e11 cm-2. A3's fit runs over 0.97-2.2e11, A1's and A2's to about 1.5e11 and from 0.7e11. Refitting digitised points with p = 1.31 reproduces 0.64 (A1), 0.61 (A2) and 0.77 (A3); over A3's window A1 gives 0.76 and A2 0.70. So the A3 excess is a window effect, and the data do not show a disorder difference.

**Literature.** Ref 21 (preprint) reports np = (5.9 +/- 0.18) and (6.24 +/- 0.33)e10 with a fixed window up to 1.2e11 and p = 1.31 [C-001]. The plotted A3 value is outside both.

**Alternatives.** None needed for the A3 offset; scatter between devices remains unmeasured.

**Standard practice.** One exponent and window for all devices, stated, with fit uncertainties (P-17). (P-3, P-15, P-17)

**Strongest reading.** The three devices' data are comparable; A1 and A2 values fall within the reported variation. The plotted A3 value does not and is not comparable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** Print all np values from one common window, with uncertainties.
- **Summary:** As plotted A3 reads 0.80 against 0.64e11, but a common window removes the gap; the sentence needs the fit corrected, not the conclusion.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
