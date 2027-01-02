# Group A: Samples, transport and current shunting

### A-01: interfaces and PMA

**Claim (verbatim).** "All the fabricated samples with Ta buffer exhibit smooth, well-defined interfaces and perpendicular magnetic anisotropy (PMA)" (Results, p. 5)

**Check.** The preprint of ref 22 [C-004] shows that at least about 1.5 nm of Ta on Bi2Se3 recovers perpendicular anisotropy (anisotropy field about 0.65 T at 2 nm) and reports 2-3 A roughness. It is the same growth recipe, not necessarily the same wafers. The buffer-free MML control is not covered by this sentence: ref 22 finds one of its six CoB layers in-plane on Bi2Se3 and about 5/6 perpendicular on Si without a buffer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-004
- **Summary:** The authors' earlier growth paper shows recovered PMA with a Ta buffer and angstrom-scale roughness.

### A-02: resistance of all samples

**Claim (verbatim).** "we measured the temperature-dependent resistance of all samples, which exhibit metallic behaviour with distinct sheet resistances RS" (Results, p. 6; Fig. 2a)

**Check.** The four curves shown rise with temperature, as stated. The MML-only sample is absent from Fig. 2a-d, and the caption of Fig. 2a names three stacks while the legend has four.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** The MML-only sheet resistance, or a statement that it was not measured.
- **Summary:** Fig. 2a shows four of the five stacks; the MML-only sample is missing.

### A-03: Bi2Se3 current fraction

**Claim (verbatim).** "In the samples containing Bi2Se3, approximately 20–35% of the total current flows through the Bi2 Se3 layer, and this fraction fBi2Se3 increases as the temperature decreases." (Results, pp. 6-7; Fig. 2b)

**Check.** Fig. 2b gives 19-35 %. Treating the Ta(2)/MML film as the parallel partner of Bi2Se3 (Fig. 2a, 290 K): 1/R_BiSe = 1/33.4 - 1/46.4 gives R_BiSe = 119 ohm/sq, a fraction 33.4/119 = 28 %, as plotted. The full layer model is in the missing supplement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2b
- **Summary:** Figure 2b and a two-resistor check from Fig. 2a agree.

### A-04: Ta(10) current split

**Claim (verbatim).** "In contrast, for the sample with the thicker Ta buffer (10 nm), the Ta layer carries a significant portion of the current (33–37%), the Bi2 Se3 layer carries 24–28%" (Results, p. 7)

**Internal evidence.** Fig. 2b (red) runs from about 24 % at 25 K to 19 % at 290 K. With the other plotted fractions the sum closes: 25 K, 34 + 24 + 42 = 100; 290 K, 37 + 19 + 44 = 100. The quoted 28 % at the top of the range would give more than 100 % at 25 K with Ta 34 % and MML 42 % (104 %).

**Alternatives.** A text typo. The two-resistor check at 290 K, 22.5/119 = 19 % (Fig. 2a), agrees with the figure.

**Literature.** Not needed.

**Standard practice.** Text and figure should agree (P-12).

**Strongest reading.** About 19-24 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2b
- **Would settle it:** The shunting table of the supplement.
- **Summary:** Fig. 2b shows about 19-24 % for Bi2Se3 in this sample, not 24-28 %.

### A-05: Ta(2) current split

**Claim (verbatim).** "the Bi2 Se3 layer conducts 28–35% of the current, while the MML carries the remaining fraction fMML of 60–65%." (Results, p. 7)

**Check.** Fig. 2b,c give 28-35 % and 60-65 %. The model itself (resistivity of each layer, MML treated as one layer) is in the missing supplement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 2c
- **Summary:** Matches the plotted fractions.

### A-06: consistency of Hall resistances

**Claim (verbatim).** "the corrected Hall resistivities exhibit close agreement across samples, confirming the reproducibility and uniformity of the MML quality within the heterostructures." (Results, p. 9; Fig. 2e,f)

**Internal evidence.** R_AHE agrees within about 7 % and 2R_PHE within about 25 % (MML highest) for the four stacks shown; Ta/MML/Pt is absent. The plotted quantities are resistances in ohm, not resistivities, and how shunting was 'corrected' is left to the supplement.

**Alternatives.** Similar anomalous Hall values do not show identical magnetic states: ref 22 [C-004] finds one layer of a buffer-free MML lies in-plane.

**Literature.** [C-004].

**Standard practice.** Magnetization per sample would test uniformity (P-5).

**Strongest reading.** The Hall responses of the four stacks shown are similar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 2f; C-004
- **Would settle it:** M_s and anisotropy field for each measured film.
- **Summary:** Four of five stacks agree to about 10-25 %; the correction is not described in the main text.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
