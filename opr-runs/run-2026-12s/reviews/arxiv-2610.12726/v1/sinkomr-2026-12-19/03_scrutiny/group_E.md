# Group E: Muon sites, site ratios and dipolar-field calculations

### E-01: Two predicted muon sites in Ba3HoRu2O9

**Claim (verbatim).** "the algorithm identifies two stable muon stopping sites: the first at fractional coordinates (0.269, 0.356, 0.275) corresponding to the Wyckoff 24l position with a calculated dipolar field of 1678.3 G, and the second at (0.368, 0.272, 0.250) on the Wyckoff 12j position with a field of 1447.8 G" (p. 9)

**Internal evidence.** Only the output is given: coordinates, Wyckoff labels, one field per site, and Fig. 9 (3D "basin projections" with a dimensionless "Stability Index"). No site energies, distances to oxygen, host relaxation, or zero-point treatment appear, though the method has them (p. 9 lists "5000 training iterations ... 500 Newton-Raphson steps for structural relaxation"). The code is not public ("protected by a copyright agreement"). The paper's field values use point dipoles from a magnetic structure with a doubled cell (K1 = (0.5 0 0)); the symmetry equivalents split into inequivalent sites in that cell, but only one field per Wyckoff site is quoted.

**Literature.** The method paper (C-002, full text) benchmarks MEOWN on eleven compounds, including these two; for them it cites the present paper as the experimental reference ("∼ 1300–1700 G distribution [58]"; [58] = this arXiv paper), so the Ho and Gd entries are not an independent check. It states that MEOWN is "not intended to replace full first-principles DFT+µ calculations when subtle electronic-structure or transferred Fermi-contact hyperfine effects are required". C-003 (full text): "muon sites cannot be determined reliably on the basis of the electrostatic potential alone" (MEOWN adds MLIP relaxation, which this paper does not report for these sites).

**Alternatives.** Muon sites in oxides are normally close to oxygen (O–µ bonds); a different site, or a different relaxed geometry, changes the dipolar field at the site by a large factor; the dipolar sum also leaves out any contact hyperfine field.

**Standard practice.** Compare with DFT+µ for at least one of the two compounds, or with a measured precession frequency, and report energies and relaxations (P-28).

**Strongest reading.** MEOWN returns two candidate sites per compound with computed fields of 0.8–1.7 kG (Ho) and 3.2–5.1 kG (Gd); their correctness is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 9; C-002; C-003
- **Would settle it:** A DFT+µ run or an independent muon-site prediction for Ba3HoRu2O9, with energies.
- **Summary:** The sites are an unvalidated output of the authors' own code, whose Ho and Gd benchmark cites this paper.

### E-02: Input moments of the dipolar sums

**Claim (verbatim).** "we calculated the dipolar fields for both scenarios using their respective saturation effective magnetic moments" (p. 9)

**Check.** The moments are Ho = 4.952 µB, Ru = 0.524 µB (K1) and Ho = 4.127 µB, Ru = 1.105 µB (K2), with Gd = 7.94 µB and Ru = 1.7 µB for the Gd compound. The paper cites [18] in the sentence before and gives no temperature. Phase 7 read the Supplemental Material that is appended to the arXiv file of [18] (C-001): its Table 1 lists, at T = 8.1 K, Ho 4.952 µB and Ru 0.524 µB for K1 and Ho 4.127 µB and Ru 1.105 µB for K2, exactly the values used. So the inputs are traceable to the cited neutron refinement, at 8.1 K. They are not "saturation" moments in the sense of the same table (5.856 µB, 4.920 µB for Ho at 1.5 K) nor of the main text of [18], which says the Ho moment is "nearly saturated (~10.1 µB) at T = 8.1 K"; the main text and Table 1 of [18] differ by a factor 1.7–2.4 for Ho, and I could not resolve this from the file. Dipolar fields scale linearly with the moments, so the choice moves the calculated fields by that factor (and by about 18 % between 8.1 K and 1.5 K), which matters for any quantitative agreement (E-04). (First version of this block said that no source existed and rated it Unsupported, Major, Low; that was an error from not having read the Supplemental Material, corrected in Phase 7.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-001
- **Would settle it:** State the temperature and table the moments come from, and give the fields with the moments of the lowest-temperature refinement.
- **Summary:** The moments are the 8.1 K values of Table 1 of [18]'s Supplemental Material, not saturation moments; no temperature is stated.

### E-03: A1/A2 not locked at 2:1 "confirms that the signals in the Ho compound are driven by genuine magnetic phase coexistence"

**Claim (verbatim).** "This strong temperature dependence confirms that the signals in the Ho compound are driven by genuine magnetic phase coexistence" (p. 5)

**Internal evidence.** The reasoning (p. 5) is that for a static state tied to crystal geometry "this ratio should remain locked at 2:1". Fig. 4: the ratio is 0.7–1.8 below 9 K, 3.1 at 10 K, 0.3–0.9 at 20–46 K, and 1.1–1.7 at 50–100 K. The 2:1 expectation is the multiplicity ratio of the 24l and 12j sites, but a fast and a slow component do not have to follow site populations: their weights depend on each site's field and rate, and the paper does not assign A1 or A2 to either site. At 60–100 K, where the paper treats the sample as paramagnetic and no coexistence of magnetic phases is expected, the ratio is also not 2:1 and varies between 1.1 and 1.7 within errors of ±0.3 (Fig. 3a). The large excursions at 35 K and 46 K coincide with the amplitude swaps of B-05, which are consistent with fit degeneracy.

**Literature.** C-001 reports K1 + K2 coexistence only below TN2 (≈ 10 K); the ratio at 10–46 K cannot be linked to it.

**Alternatives.** Fit degeneracy; temperature-dependent site-specific fields; unequal site occupation.

**Strongest reading.** The amplitude ratio varies with temperature by a factor ≈ 10, including where no magnetic phase coexistence is claimed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 3a, p. 5; C-001
- **Would settle it:** A fit with shared, temperature-independent site fractions, or a measurement above 60 K showing whether the ratio is constant.
- **Summary:** The ratio varies as much above 50 K as below, and the 2:1 benchmark is not tied to either site.

### E-04: "Excellent quantitative agreement" between calculated and Redfield fields

**Claim (verbatim).** "The calculated dipolar fields across the coexisting K1 and K2 domains span a broad range (from ∼ 776 G to ∼ 1678 G), providing excellent quantitative agreement with the dynamic root-mean-square local field (Hloc ∼ 1412–1488 G) extracted from our Redfield LF decoupling analysis." (p. 9)

**Internal evidence.** The comparison sets four calculated fields (777, 1273, 1448, 1678 G) against two values (1412, 1488 G). Any number between 777 and 1678 G falls "within" the range, so the agreement does not discriminate between models. The Redfield values come from C-05 (Contradicted: Eq. 4 with the plotted curves gives ≈ 50–70 G). Hloc was fitted to λ2 only, the slow component, while the calculated fields are for both sites. The calculated fields depend on moments taken at one temperature (8.1 K, E-02) and on unvalidated sites (E-01). A field of 1.5 kG corresponds to 20 MHz, which is not the λ2 scale of 0.2–0.6 µs⁻¹ either.

**Alternatives.** The agreement is within the range by construction.

**Standard practice.** Compare quantities that are measured independently: a precession frequency, or the ZF rate at a site (P-15, P-17).

**Strongest reading.** The computed fields are of the order of 1 kG; the measured quantity they are compared with does not hold up.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p. 9, Table I
- **Summary:** A range of 0.8–1.7 kG matches any value in it, and the compared Redfield Hloc is itself inconsistent.

### E-05: Gd fields "align perfectly" with the Gaussian relaxation

**Claim (verbatim).** "This larger and more discrete field scale aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (p. 9)

**Internal evidence.** The computed Gd fields are 3247.9 and 5095.2 G. The Gaussian rate in Fig. 3d is σ = 0.106–0.262 µs⁻¹ (5 K: 0.133; peak 0.262 ± 0.005 at 15 K; 50 K: 0.106). With γμ = 0.08516 rad µs⁻¹ G⁻¹ that is a field width of 1.2–3.1 G, 1000–4000 times below the computed fields, and already present at 50 K. A static field of 3–5 kG would give precession at 44–69 MHz, which cannot appear as a 1–3 G Gaussian width. The fitted σ therefore does not measure the computed field scale, and the sentence offers no quantitative test of it. What the ZF data do show is a loss of ≈ 70 % of the sample asymmetry below 14.5 K (Fig. 3c), about the 2/3 that a static powder state with fields at all muon sites is expected to lose to fast precession at a pulsed source; that loss is compatible with kG-scale static fields in the Gd compound, but it does not measure them either (the lost part is not observed).

**Alternatives.** The Gaussian is a nuclear-dipolar-scale tail of the surviving 1/3 (D-02).

**Strongest reading.** The calculation gives kG-scale static fields for Gd, compatible with the ≈ 2/3 loss of ZF asymmetry; the fitted Gaussian width is not a test of them, and "aligns perfectly" is not a measured agreement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d, p. 9
- **Summary:** Calculated 3–5 kG fields fit the ≈ 70 % ZF loss, but the 1–3 G Gaussian width is no test of them, so "aligns perfectly" is not shown.
- **Phase 7 note:** first version: Contradicted, Major, High; re-judged because the block for D-02 already says the Gaussian width describes the surviving tail and not the field scale, so a mismatch of σ with the computed field is no contradiction of the paper's data.

### E-06: Novelty of ML muon-site modelling

**Check.** The statement is asserted. Muon-site prediction by electrostatic potential and relaxation has a literature that the paper does not cite; the method is the authors' own, in an unreviewed preprint [35] with a code-availability restriction. C-003 (opened) is one such source for the "unperturbed electrostatic potential" approach.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** An asserted novelty claim with no comparison to existing site-prediction methods.

### E-07: The measured distribution as a consequence of K1 and K2 domains

**Claim (verbatim).** "the heavily distributed internal fields and the incomplete LF decoupling up to 46 K are direct microscopic consequences of muons sampling these coexisting K1 and K2 magnetic phases" (p. 9; Abstract)

**Internal evidence.** (a) The coexistence of K1 and K2 holds only below TN2 ≈ 10 K (C-001); the paper puts incomplete decoupling "up to 46 K" into the same explanation. (b) A "broad field distribution" has not been measured: no oscillation, no field histogram; the quoted measurement is Hloc, which is C-05. (c) The model has two sites per phase (E-01), and the paper itself notes that the multi-site picture "does not account for the persistent spin dynamics"; so it explains at most the number of components. (d) The agreement with Hloc is E-04. (e) The K2 domains have a shorter correlation length (C-001), which the dipolar sum, a perfect-order calculation, ignores.

**Alternatives.** Two muon sites in a single phase; dynamics; large static fields.

**Standard practice.** A model that predicts ZF line shape or a precession frequency and is compared with a measurement (P-28).

**Strongest reading.** A model with two sites in each of two magnetic phases is compatible in kind with a multi-component ZF signal at low temperature; it is not tested, and does not reach 46 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05, E-04
- **Basis:** paper: p. 9, Fig. 9; C-001; C-002
- **Would settle it:** An independent site calculation and a ZF fit of the Ho data with the predicted fields and fractions.
- **Summary:** A two-site, two-phase model is compatible in kind with several components below 10 K; it is untested and not applicable up to 46 K.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-07
- Registry changes made in this phase: none
- Phase 7 changes: E-02 (Unsupported, Major, Low → Partially Supported, Minor, Medium) and E-05 (Contradicted, Major, High → Partially Supported, Minor, Medium); see `07_verification.md`.
