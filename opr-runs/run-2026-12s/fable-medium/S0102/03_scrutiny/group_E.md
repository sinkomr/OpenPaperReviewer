# Group E: Muon-site and dipolar-field calculations

References [18] and [35] were read in full for this group (see `04_references/ref_18.md` and `04_references/ref_35.md`). γµ/2π = 0.013554 MHz/G.

### E-01: Two muon sites and K1-phase dipolar fields in the Ho compound

**Claim (verbatim).** "the algorithm identifies two stable muon stopping sites: the first at fractional coordinates (0.269, 0.356, 0.275) corresponding to the Wyckoff 24l position with a calculated dipolar field of 1678.3 G, and the second at (0.368, 0.272, 0.250) on the Wyckoff 12j position with a field of 1447.8 G" (Sec. III, p. 9; Fig. 9a–c)

**Internal evidence.** The coordinates are consistent with the Wyckoff labels in P63/mmc: (x, y, z) general is 24l and (x, y, 1/4) is 12j. The input moments, Ho = 4.952 µB and Ru = 0.524 µB, are the K1 values refined at 8.1 K in Table 1 of [18] [C-001]; the paper calls them "saturation" moments, but the 1.5 K values in the same table are 5.856 and 0.574 µB. Beyond grid and iteration counts and Fig. 9, nothing is given: no site energies, muon–oxygen distances or relaxed structure. Fig. 9a draws the sites in a cell without Ba or O atoms; Fig. 9b,c plot a "Stability" in "sqrt-eV" with the stars on the high part of the surface, which the caption calls "potential minima". One field is quoted per site, to five significant figures. In the K1 = (0.5 0 0) antiferromagnet the 24 (or 12) crystallographic copies of a site are not magnetically equivalent, so a set of fields per site is expected; [35] refers to "symmetry-equivalent magnetic sub-orbits" [C-002] but neither text lists them.

**Literature.** [35] describes the code as a classical electrostatic model with machine-learned and tight-binding relaxation and a point-dipole sum, "not intended to replace full first-principles DFT+µ calculations", and reports agreement with measured fields for other materials (for example 2234 G calculated against 2280 G measured in CoF2) [C-002]. For the two ruthenates its "experimental" column cites the present paper, so there is no independent check for these compounds. DFT+µ is the established approach [C-004, abstract only].

**Alternatives.** Other candidate sites of similar energy.

**Standard practice.** Site energies, distances, all inequivalent fields and a position uncertainty (P-3, P-26): needed for E-05 and E-06, optional here.

**Strongest reading.** A classical model yields two candidate sites, at which a point-dipole sum over the 8.1 K K1 structure of [18] gives fields of order 1.4–1.7 kG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 9; C-001; C-002
- **Would settle it:** Site energies, muon–oxygen distances and the full list of fields over the magnetically inequivalent copies of each site, cross-checked by DFT+µ for at least one site.
- **Summary:** The sites and fields are model output with no energies, distances or spread given and no independent validation for this compound; the moments are 8.1 K values, not saturation values.

### E-02: K2-phase dipolar fields at the same sites

**Claim (verbatim).** "the spatial muon coordinates remain structurally identical, but the differing magnetic spin texture yields significantly altered dipolar fields of 1273 G for the 24l site and 776.8 G for the 12j site" (Sec. III, p. 9)

**Internal evidence.** That the sites do not change is true by construction: the site search is electrostatic and does not depend on the magnetic structure. The input moments, Ho = 4.127 µB and Ru = 1.105 µB, are the K2 values at 8.1 K in Table 1 of [18] [C-001] (4.920 and 0.995 µB at 1.5 K). As in E-01, one field per site is given, although K2 = (0.25 0.25 0) with an up-up-down-down arrangement makes the copies of each site inequivalent. [35] reports only the K1 case, so the K2 numbers appear in this paper alone.

**Literature.** As for E-01 [C-002].

**Alternatives.** As for E-01.

**Standard practice.** As for E-01 (P-3, P-26).

**Strongest reading.** With the 8.1 K K2 structure of [18], a point-dipole sum at the same two candidate sites gives fields of order 0.8–1.3 kG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 9; C-001; C-002
- **Would settle it:** The distribution of fields over all copies of each site for the K2 structure, with the moments at the temperature of the comparison.
- **Summary:** Model output for one representative copy of each site, with 8.1 K moments; the spread over inequivalent copies is not given.

### E-03: Gd-compound sites and dipolar fields

**Claim (verbatim).** "utilizing the saturation moments of Gd = 7.94 µB and Ru = 1.7 µB, the model also predicts two distinct stopping sites. Both are located at general 24l Wyckoff positions ... yielding much larger static dipolar fields of 3247.9 G and 5095.2 G, respectively." (Sec. III, p. 9; Fig. 9d–f)

**Internal evidence.** A dipolar field needs a magnetic structure. The paper states none for Ba3GdRu2O9 and cites no diffraction study of it; the introduction says only that heavier rare earths show "a single antiferromagnetic transition around 10-15 K". The moment 7.94 µB equals g√(S(S+1)) = 2√(3.5 × 4.5) = 7.94 µB, the paramagnetic effective moment of Gd3+; the saturated ordered moment is gS = 7.0 µB. No source is given for Ru = 1.7 µB.

**Literature.** [35] lists the input for this compound as "k1 = (0.5, 0, 0)" with Gd = 7.94 and Ru = 1.70 [C-002], that is, the propagation vector of the Ho compound's K1 phase. Its comparison column for Gd reads "Strong static Gd3+ dipolar field" and cites the present paper. [21] reports a magnetic anomaly at 14.8 K from susceptibility and specific heat, not a magnetic structure [C-007].

**Alternatives.** Any other antiferromagnetic arrangement would give different fields.

**Standard practice.** A stated magnetic structure with a source, and ordered moments (P-14, P-26). Needed for this claim.

**Strongest reading.** If Ba3GdRu2O9 had the K1 structure of the Ho compound with 7.94 µB and 1.7 µB moments, a point-dipole sum at two candidate sites would give fields of 3–5 kG. That the fields are in the kilogauss range for any ordered arrangement of 7 µB moments is plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9 (no magnetic structure stated; 7.94 µB); p. 2 (no structure cited for Gd); C-002
- **Would settle it:** A magnetic structure for Ba3GdRu2O9 from diffraction, or the calculation repeated over the candidate structures with gS = 7 µB, giving a range of fields.
- **Summary:** The fields rest on a magnetic structure the paper does not state (the Ho K1 vector, per [35]) and on the paramagnetic effective moment used as an ordered moment.

### E-04: Calculated Gd fields "align perfectly" with the Gaussian relaxation

**Claim (verbatim).** "This larger and more discrete field scale aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (Sec. III, p. 9)

**Internal evidence.** The calculated fields are 3247.9 G and 5095.2 G. Static fields of that size correspond to precession at 0.013554 × 3247.9 = 44 MHz and 0.013554 × 5095.2 = 69 MHz. The observed Gaussian rate is σ = 0.105–0.26 µs⁻¹ (Fig. 3d), a field width of σ/γµ = 1.2–3.1 G. The two differ by a factor of about 1000 to 4000. Fields of 3–5 kG would not appear as a slow Gaussian decay; they would appear as lost asymmetry, which is what Fig. 3c shows (C-02). The Gaussian term is also present at 50 K, where the static dipolar field of ordered moments is zero. Two unequal fields (ratio 1.57) at two sites are, by the paper's own reasoning for the Ho compound, a spread and not a "discrete" single scale.

**Literature.** A Gaussian relaxation rate equals γµ times the width of the static field distribution [C-003].

**Alternatives.** None that reconciles a 3–5 kG static field with a 0.1–0.26 µs⁻¹ Gaussian rate.

**Standard practice.** Agreement between a calculated field and a measured rate is claimed only after converting one into the units of the other (P-16, P-24).

**Strongest reading.** Calculated fields in the kilogauss range are consistent with the loss of about two thirds of the asymmetry below 14.5 K. They are not consistent with the Gaussian term being their signature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: p. 9 (3247.9 G, 5095.2 G); Fig. 3d (σ = 0.105–0.26 µs⁻¹); Fig. 3c (Gaussian term at 50 K); C-003
- **Would settle it:** The measured precession frequencies in the ordered state from a continuous source, compared with the calculated fields.
- **Summary:** The calculated fields are 3–5 kG; the Gaussian rate corresponds to 1–3 G and exists at 50 K, so the two differ by three orders of magnitude.

### E-05: "Excellent quantitative agreement" between calculated fields and Redfield Hloc

**Claim (verbatim).** "The calculated dipolar fields across the coexisting K1 and K2 domains span a broad range (from ∼ 776 G to ∼ 1678 G), providing excellent quantitative agreement with the dynamic root-mean-square local field (Hloc ∼ 1412–1488 G) extracted from our Redfield LF decoupling analysis." (Sec. III, p. 9)

**Internal evidence.** (i) The Hloc values of 1412–1488 G do not reproduce the plotted Redfield fits; through Eq. 4 the plotted rates correspond to 44–68 G (D-04). With those, the calculated fields are 11 to 38 times larger than the fitted amplitude. (ii) The two quantities are different in kind: the calculation gives the static field of the ordered moments, the Redfield parameter the amplitude of the fluctuating part. (iii) The comparison is not diagnostic: Table I gives 842 G and 781 G at 50 K and 60 K, inside the same "776–1678 G" range, in the paramagnetic state where the static fields of the K1 and K2 structures are zero. (iv) Four calculated values, each one representative copy of a site (E-01, E-02), are compared with two fitted values without uncertainties; a range of 776–1678 G would "agree" with any value within a factor of two.

**Literature.** None cited.

**Alternatives.** Coincidence of scale between two kilogauss-range numbers.

**Standard practice.** A quantitative comparison needs the same physical quantity on both sides and uncertainties (P-16, P-25, P-26).

**Strongest reading.** The calculated static fields are of order 1 kG. The data offer one direct handle on static fields of that size, the recovery of asymmetry in longitudinal field, and it is not used: the powder average gives recovered fractions of 0.81–0.96 at 3000 G for 1678–777 G, against 0.47 observed (D-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: p. 9; Table I (842 G and 781 G in the paramagnet); Eq. 4 and Fig. 7 (D-04)
- **Would settle it:** Comparison of the calculated static fields with a measured static quantity: precession frequencies from a continuous source, or the LF recovery curve of the initial asymmetry.
- **Summary:** The Hloc values compared do not reproduce the plotted fits, are a fluctuating amplitude and not a static field, and take similar values in the paramagnet, so the agreement is not a test.

### E-06: Calculations confirm that the broad field distribution arises from coexisting domains at different sites

**Claim (verbatim).** "machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites" (Abstract; Sec. III, pp. 9, 11; Sec. IV)

**Internal evidence.** A calculation can confirm the origin of a measured field distribution only if a field distribution has been measured. None has: there are no oscillations, the ordered-state signal is in the lost asymmetry (B-03, B-04), and the one "local field" extracted from data does not reproduce its own fits (D-04) and is not a static quantity (E-05). The coexistence of K1 and K2 domains is an input to the calculation, taken from [18]; a calculation that assumes it cannot confirm it. The output is four numbers, 776.8, 1273, 1447.8 and 1678.3 G: four discrete fields, which would give four precession lines if resolved, not by itself a "broad distribution". The site model has no independent validation for this compound (E-01).

**Literature.** [18] establishes the K1 and K2 structures and their coexistence below TN2 by powder neutron diffraction [C-001]. [35] describes the code [C-002].

**Alternatives.** The lost asymmetry is explained equally by a single well-defined field above the instrument's frequency limit (B-04). The calculation does not discriminate, since all four values lie at 10.5–22.7 MHz.

**Standard practice.** Independent validation of the sites (P-26), a measured quantity to compare with (P-12), and a conclusion no stronger than the comparison (P-13).

**Strongest reading.** Taking the two magnetic structures of [18] as given, a classical dipole sum at two candidate muon sites gives static fields of 0.8–1.7 kG. Fields of that size are large enough to account for the absence of resolved precession and the loss of asymmetry at ISIS below TN2. This narrower statement stands; it explains why the field distribution could not be measured, and it does not confirm its breadth or its origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: p. 9 (four calculated fields; coexistence taken from [18]); Fig. 3a (lost asymmetry); p. 3 (no oscillation); C-001; C-002
- **Would settle it:** Resolved zero-field precession spectra from a continuous source, compared line by line with the fields calculated for every inequivalent copy of each site in the K1 and K2 structures, weighted by phase fraction.
- **Summary:** No field distribution was measured to compare with, and domain coexistence is an input from [18]; the calculation shows only that fields of about 1 kG are expected, enough to explain the lost signal.

### E-07: Two sites explain the two exponential components

**Claim (verbatim).** "The identification of multiple stopping sites with structural multiplicities 24l and 12j in the Ho compound naturally explains the baseline origin of the two-component exponential relaxation." (Sec. III, p. 9)

**Internal evidence.** Two components are present at all temperatures up to 100 K (Fig. 3a,b), which is what two muon sites with different couplings predict, and λ1/λ2 ≈ 3 at 100 K (0.45 against 0.15 µs⁻¹). The assignment is plausible. It is not tested: the amplitude ratio in the paramagnet is 1.0–1.7 (Fig. 4), not the 2 that the paper says multiplicities 24 and 12 would give (p. 5); site energies, which decide the populations, are not reported (E-01); and the calculated paramagnetic couplings at the two sites are not compared with λ1/λ2. The paper also uses the same two components as evidence of heterogeneous magnetic regions (B-02), which this assignment makes unnecessary. For the Gd compound the same method gives two sites, but that fit has one exponential and one Gaussian.

**Literature.** [35] for the method [C-002].

**Alternatives.** A continuous distribution of rates; a minority phase.

**Standard practice.** An assignment is tested by a predicted ratio (P-7, P-26). Optional for the claim as worded ("baseline origin").

**Strongest reading.** Two candidate muon sites offer a plausible, untested origin for the two relaxation components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 9; Fig. 3a,b; Fig. 4 (ratio 1.0–1.7 at 50–100 K); p. 5
- **Would settle it:** Site energies and the dipolar coupling tensors at the two sites, giving a predicted amplitude ratio and λ1/λ2 for the paramagnetic state.
- **Summary:** Two sites are a plausible origin of the two components, consistent with their presence to 100 K, but the predicted populations and rate ratio are not compared with the data.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06 (F-01)
- Registry changes made in this phase: none
