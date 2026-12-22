# Group D: seed layer and two-step film

### D-01: seed thickness

**Check.** XRR model of 4.2 nm in Fig. S4; the simulation departs from the data at low angle and no roughness, density or uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** XRR supports about 4 nm.

### D-02: seed layer continuous

**Check.** AFM peak-to-valley of about 1.5 nm is well below the 4.2 nm average thickness, so open areas wider than the AFM tip would appear as deeper holes. Gaps narrower than the tip are not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Coverage supported down to AFM lateral resolution.

### D-03: seed layer mitigates degradation

**Claim (verbatim).** "We mitigate this degradation using an initial TiN seed layer grown at 850 °C." (Abstract)

**Internal evidence.** Over about 1 µm fields, Fig. 4c (no seed) shows voids along roughly a third of the interface; Fig. 6d (seed) shows six smaller ones covering about a tenth (my estimate from the images, uncertain to perhaps a factor of 1.5). The unseeded lamella is from a 54 nm film and the seeded one 75 nm, so the seeded film saw 1150 °C for longer if rates were similar, which would favour the conclusion.

**Literature.** Low-temperature nucleation layers are an established device; none is needed to read the images.

**Alternatives.** Run-to-run or lamella-to-lamella variation, or a difference in lamella thickness changing void contrast: not excluded with one lamella each.

**Standard practice.** P-4, P-8, P-11: a second growth and a quantified void density.

**Strongest reading.** In the one pair compared, the seeded film has visibly fewer and smaller interfacial voids; voids remain, as the paper says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 6d
- **Summary:** Visible reduction in one seeded/unseeded pair.

### D-04: no distinct seed interface

**Check.** The high-resolution panel of Fig. 6d shows no contrast boundary in the lower 5 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Fig. 6d.

### D-05: Tc of seeded film

**Check.** The Fig. 6c inset shows zero resistance near 5.81 K, matching 5.8 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the inset.

### D-06: RRR 12.2

**Claim (verbatim).** "a residual resistivity ratio of 12.2" (Abstract)

**Internal evidence.** Pixel reading of Fig. 6c: ρ300 = 13.6 ± 0.1 and low-temperature plateau 1.11 ± 0.03 µΩ·cm, ratio 12.3, matching the panel's 12.25. The panel's ρ300 = 14.5 and ρ0 = 1.19 labels give the same ratio but disagree with the curve and, for ρ300, with the caption (13.6). The caption pair 13.6/1.19 would give 11.4.

**Literature.** Higher than the 2.1-2.6 of two other recent TiN/sapphire preprints [C-009, C-003].

**Alternatives.** RRR is independent of thickness and geometry factors, so the label conflict does not affect it.

**Standard practice.** One film, no uncertainty (P-2).

**Strongest reading.** The plotted curve gives RRR ≈ 12.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Summary:** The plotted curve gives 12.3.

### D-07: 1.19 µΩ·cm at 10 K

**Claim (verbatim).** "and a resistivity of 1.19 µΩ·cm at 10 K" (Abstract)

**Internal evidence.** The body calls 1.19 the residual resistivity ρ0 from a Bloch-Grüneisen fit (not shown). The plotted curve in Fig. 6c sits at 1.11 ± 0.02 µΩ·cm from 10 to 30 K (pixel reading of the embedded image, calibrated on the axis ticks), about 7 % lower; the figure's own dashed ρ0 line is drawn near 1.17, above the curve. Independently of pixels, the caption's 13.6 and the panel's RRR 12.25 give 13.6/12.25 = 1.11. The panel also labels ρ300 = 14.5 while the caption gives 13.6 and the curve ends at 13.6; 14.5/13.6 and 1.19/1.11 are the same factor, which suggests two normalizations (for example two thickness values) are mixed in one panel. Which one is right cannot be told from the paper.

**Literature.** Either value is below the 2.6 µΩ·cm listed for TiN on sapphire by Terai et al. [C-001].

**Authors' best reply.** The labels agree with each other (14.5/1.19 = 12.2), and 1.19 is a fitted ρ0. That would make the curve and caption wrong instead, and a fitted ρ0 above the flat low-temperature data would not describe them; the abstract states 1.19 as the value at 10 K.

**Alternatives.** (a) Curve plotted with a different thickness from the labels; (b) fit ρ0 offset from the data. Neither is addressed.

**Standard practice.** P-2, P-5, P-7: thickness with uncertainty, one consistent data set and the fit.

**Strongest reading.** ρ(10 K) of the seeded film is about 1.1-1.2 µΩ·cm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c and caption
- **Would settle it:** The raw R(T), thickness and geometry factor, with labels, caption and abstract regenerated from them.
- **Summary:** Plotted curve reads about 1.11, not 1.19, and ρ300 labels conflict; the correction is small.

### D-08: higher RRR shows less scattering

**Claim (verbatim).** "The seeded film exhibits the highest RRR measured in this study … This improvement supports diminished defect and interface scattering." (III.D)

**Internal evidence.** RRR 12.25 against 9.7 for the 1150 °C unseeded film, thicknesses 75 and 76 nm. The paper's thickness match is a real strength. One film each, no replicates.

**Literature.** No outside test.

**Alternatives.** Run-to-run variation in source flux, stoichiometry or thickness; the other films in Fig. 2b show how much RRR can move (7.2 to 9.7 between 1100 and 1150 °C).

**Standard practice.** P-8: repeat growths.

**Strongest reading.** The seeded film measured has the highest RRR; attributing the gain to the seed is suggestive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 6c
- **Would settle it:** Two or more seeded and unseeded growths of matched thickness.
- **Summary:** One pair of films cannot separate the seed effect from run-to-run scatter.

### D-09: Bloch-Grüneisen temperature

**Check.** Kozma's abstract gives 746-769 K as the best TiN Debye temperature and notes a wide spread in the literature [C-012]; Steneteg's abstract does not mention it [C-013]. 678 K is comparable. The fit and its form are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-012
- **Summary:** Within the quoted literature range; fit not shown.

### D-10: 3.4 nm safety margin

**Check.** With the full peak-to-valley assigned to thickness, as the sentence says, 4.2 − 1.5 = 2.7 nm. 3.4 is about 4.2 − 0.75, half the range. Coverage (D-02) still follows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SI IV, Fig. S4
- **Would settle it:** Correct the number.
- **Summary:** 4.2 − 1.5 = 2.7 nm.

## Group D summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06, D-07
- Registry changes made in this phase: D-10 added
