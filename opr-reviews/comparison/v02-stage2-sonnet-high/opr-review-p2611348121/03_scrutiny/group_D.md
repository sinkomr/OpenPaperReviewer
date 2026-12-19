# Group D: Method demonstration, validation and orientation dependence

Sources opened for this group: C-006 (Asaad et al. 2020, ref. [14]) for D-01. Figures 3, 4 and 7 were read at 200 to 350 dpi.

### D-01: a spatial triangulation method is demonstrated

**Claim (verbatim).** "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot." (Abstract)

**Internal evidence.** The procedure is described (pp. 2 to 3, App. C) and applied to the data of [15] and to synthetic cases (Fig. 2, 3, 7, 8). The combination of the two kinds of observable is what Fig. 8 shows. The claim as written is that a method that combines these two observables is demonstrated; whether its output is accurate is the subject of C-01 and D-02. Code and the intermediate data are not available (P-1, P-2).

**Literature.** C-006 triangulates a donor from relative capacitive couplings to several gates with a least-squares probability density and 68 % and 95 % regions; that is a related but different observable. The paper under review adds the time-domain lever arms.

**Alternatives.** Not a causal claim.

**Standard practice.** Demonstration of a method normally includes an implementation detail sufficient to repeat it; here the search, the interpolation and the sign convention are described only in outline.

**Strongest reading.** As written: a procedure combining the two observables is defined and run on one experimental TLF and on synthetic fluctuators.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 2 to 3, Fig. 2, Fig. 3, Fig. 8; C-006
- **Summary:** The procedure is defined and run; the claim says "demonstrate a method", not that it is validated.

### D-02: validation with synthetic fluctuators

**Claim (verbatim).** "Validation of the localization procedure using synthetic fluctuators and its sensitivity to measurement uncertainty." (Fig. 3 caption)

**Internal evidence.** Five synthetic fluctuators are used (Fig. 3a; Fig. 7a to d): three horizontal (y, x, y) and two vertical (circled one at 6 eÅ in Fig. 3; 2 eÅ in Fig. 7b). The inputs are the simulator's own outputs, so the forward model is identical to the inverse model, and no geometry, permittivity or interpolation mismatch is present. The tests show: Fig. 3b (assumed 50 µV and 1 µeV/mV): a large volume, z about 5 to 79 nm, dipoles 3 to 10 eÅ; Fig. 3c (20 µV and 0.1 µeV/mV): a thin column, z about 16 to 38 nm. Fig. 7: horizontal cases give regions tens of nm across, and for (c), the 9 eÅ x-oriented case, the surviving configurations are mostly 2 and 3 eÅ (orange, green), with only small multicoloured patches near the cross; (d) is a very large region. The vertical case (7b) is a column of about 40 nm in z with a second, separate cluster at about z = 60 nm whose magnitude (3 eÅ) differs from the true 2 eÅ. The true location is marked in Fig. 7 (inside or at the edge of the region in all four); in Fig. 3 the circled fluctuator is drawn only as an arrow in panel (a), without coordinates and not overlaid on panels (b) and (c). The authors state that further validation is needed (conclusion).

**Literature.** None needed for the check itself; a test with model mismatch is the usual standard for inversions (P-29, unverified judgement).

**Alternatives.** Not applicable.

**Standard practice.** A validation shows that the truth is recovered inside the region and that the region is not unrealistically tight, and it perturbs what is not known about the real device. Here the first holds in the four cases of Fig. 7; the second and third are not tested.

**Strongest reading.** The procedure is internally consistent: the true configuration lies in the surviving set in the four synthetic cases where it is overlaid (Fig. 7), and tighter inputs give smaller regions (Fig. 3). The caption claims a validation of the procedure and its sensitivity to measurement uncertainty, and that is what is shown. It is not a validation against model error; the paper does not say it is, and that gap is carried by C-01 and E-02.

**Phase 7 re-judgement.** Written first as Partially Supported, Major. The authors' strongest reply is that the caption claims only a same-model known-answer test and a sensitivity to measurement uncertainty, and that the conclusion itself says further validation is needed. That reply holds: a model-mismatch test is an optional control for this claim (rubric: a missing optional control is a note), the limitation is stated in the paper, and counting it here again double-counts the finding already rated Major in C-01 and E-02. Verdict set to Supported with the limit kept in the strongest reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7, App. D, p. 4
- **Summary:** Same-model synthetic tests recover the true location where it is shown and tighter inputs shrink the region; the caption claims no more, and model error is untested (see C-01, E-02).

### D-03: tighter bounds improve the localization (Fig. 3c)

**Claim (verbatim).** "Fig. 3(c) shows the localization obtained when the assumed uncertainties are reduced to 20 µV for the gate-referred voltage shift and 0.1 µeV/mV for the detuning lever arms. The tighter uncertainty bounds substantially improve the localization." (p. 4)

**Check.** Fig. 3b and 3c show a large volume against a thin column, and the quoted ranges (z = 5 to 79 nm against z = 16 to 38 nm; x = -179 to -65 against -160 to -158 nm; y = 178 to 265 against 195 to 200 nm) agree with the plots at the reading accuracy available. Note for the reader: the real intervals (about 0.05 to 0.85 µeV/mV, P and T2 about 0.2 to 0.6) bracket the two synthetic cases, yet the real localization (4 nm in z) is tighter than the 22 nm of Fig. 3c. A plausible reason is the steep depth dependence of the P lever arm close to the gate (Fig. 6b), which would make a TLF at 6 to 10 nm better constrained than the synthetic one at greater depth; the paper does not say, and no synthetic case is placed at the real position.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c, p. 4
- **Summary:** The text matches Fig. 3b and 3c; comparison with the real case is left unexplained.

### D-04: "generally more effective" for vertical fluctuators

**Claim (verbatim).** "This method is generally more effective at more precisely localizing vertically oriented fluctuators." (p. 4)

**Internal evidence.** Evidence is Fig. 3 and Fig. 7: two vertical and three horizontal synthetic cases, with the vertical ones localized to a column (22 nm in Fig. 3c; about 40 nm in Fig. 7b) and the horizontal ones to regions of tens of nm or more. The explanation offered (larger lever arms) is not supported by shown numbers (D-06). With two vertical cases at different positions and magnitudes the "generally" is an extrapolation. Physical plausibility is good: a vertical dipole couples to the vertical field between the gate and the 2DEG, as the capacitor estimate in C-01 shows, while a horizontal dipole couples only through fringing fields.

**Literature.** none opened.

**Alternatives.** The better localization for the vertical cases could come from their positions (near the top, where the gate lever arms vary most) as well as from their orientation.

**Standard practice.** A generalization over orientations would use several positions for each orientation (P-20).

**Strongest reading.** In the five synthetic cases tested, the two vertical ones were localized to smaller volumes than the three horizontal ones, and a physical reason is plausible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7, App. D
- **Would settle it:** localization results for a grid of synthetic positions at each orientation with the mean volume per orientation
- **Summary:** Two vertical against three horizontal synthetic cases support a plausible trend, not "generally".

### D-05: vertical fluctuators "much more likely" to be measured

**Claim (verbatim).** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment." (p. 4)

**Internal evidence.** Fig. 4d counts configurations whose simulated shift is below the 20 µV noise threshold. Read from the bars (+/-0.2 x10^6): vertical about 1.0 x10^6, x about 4.7 x10^6, y about 5.7 x10^6. The search domain has about 191 x 141 x 69 positions (the z count excludes the well and the interfaces) and 10 magnitudes, so about 1.9 x10^7 configurations per orientation (this assumes that Fig. 4 is drawn over the same domain as the search, which its axes suggest but the paper does not state; 191 x 141 x 69 x 10 = 1.86 x10^7). The fractions below threshold are then about 5 % (vertical), 25 % (x) and 31 % (y), and the fractions above threshold about 95 %, 75 % and 69 %. So a randomly drawn vertical configuration is detectable with a probability about 1.3 times that of a horizontal one (assuming a uniform prior over the search set, which the paper does not state). "Much more likely" overstates a ratio of about 1.3; the qualitative direction (vertical gives larger shifts) is correct and agrees with the text on dominating 1 eÅ for vertical configurations.

**Literature.** none opened.

**Alternatives.** The prior over orientations and positions in a real device is unknown; the real TLF's detectability also depends on its position relative to the sensor.

**Standard practice.** A probability statement needs a stated measure over configurations (P-17).

**Strongest reading.** Vertical dipoles give a larger sensor shift on average, so a larger share of vertical configurations exceeds the 20 µV threshold (about 95 % against about 70 to 75 %).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 4
- **Would settle it:** the fractions above threshold stated per orientation, with the assumed prior
- **Summary:** The direction is right; the figure's counts imply about 95 % against 70 to 75 %, which is not "much more likely".

### D-06: larger lever arms for vertical synthetic fluctuators

**Claim (verbatim).** "Additionally, among the synthetic TLFs tested, vertically oriented fluctuators exhibit, on average, larger gate-TLF detuning lever arms than their horizontally oriented counterparts." (p. 4)

**Check.** No lever-arm values for the five synthetic fluctuators are shown anywhere; Fig. 6b gives the P lever arm along one depth linecut for one unspecified dipole, and App. D cites "Fig. 6(b)" for this point, which does not show orientations. The statement is plausible (C-01 estimate and D-04) but is asserted without data, and "on average" over five fluctuators of different positions and sizes does not control for position. It is testable: a table of simulated lever arms per synthetic fluctuator would settle it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, App. D, Fig. 6b
- **Would settle it:** the simulated lever arms (all five gates) for each synthetic fluctuator
- **Summary:** Plausible, but no data are shown and Fig. 6b does not compare orientations.

### D-07: "applicability ... across a range of fluctuator positions, electric dipole moments, and orientations"

**Claim (verbatim).** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations" (Conclusion, p. 5)

**Internal evidence.** The range is five synthetic fluctuators (D-02). For the horizontal ones the surviving region is large and includes all dipole magnitudes tested (App. D: "all electric dipole moments tested are represented in the shortlisted TLF configurations for all horizontally oriented fluctuators"), and a "handful" with the wrong orientation. The text itself says the localization "generally works better for vertically oriented fluctuators". So the approach was run across a range, with a very different outcome for different cases. Whether it is "applicable" in the sense of giving useful localization depends on orientation; for a horizontal TLF it did not give a localization at the nm scale.

**Literature.** none opened.

**Alternatives.** Not applicable.

**Standard practice.** "Applicability" needs the success criterion stated (P-14).

**Strongest reading.** The approach can be run for a range of positions, magnitudes and orientations in simulation and returns small regions for vertical dipoles and regions of tens of nm or more for horizontal ones. The same conclusion sentence goes on: "finding that localization is more effective for vertically oriented fluctuators".

**Phase 7 re-judgement.** Written first as Partially Supported, Major, because horizontal cases are not localized to the nm scale. The authors' strongest reply is the rest of the same sentence, which already reports that localization is more effective for vertical dipoles, and App. D says the regions for the horizontal cases are large. The registry text ends before that clause, and the review did not answer the reply. Re-read as written, "applicability of this approach across a range" means the procedure runs and returns sets that contain the truth for different positions, sizes and orientations, which the five synthetic cases show; the orientation dependence is stated by the paper, and the small number of cases is treated under D-04. No narrower form is needed, so the verdict is Supported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. D, Fig. 7, p. 4
- **Summary:** Run on five same-model synthetic cases of different position, size and orientation; the same sentence states that localization is better for vertical dipoles.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (after the Phase 7 re-judgement of D-02 and D-07; Phase 3 had 2, 4, 1)
- Claims that other groups depend on: D-02 (D-04, D-07, F-06)
- Registry changes made in this phase: none
