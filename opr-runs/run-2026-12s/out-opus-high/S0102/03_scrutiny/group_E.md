# Group E: Component-ratio test and muon-site calculations

### E-01: Ho A1/A2 departs from 2:1, confirming phase coexistence

**Claim (verbatim).** "As the data clearly shows, Ba3HoRu2O9 completely violates this rule; its A1/A2 ratio fluctuates wildly and deviates heavily from the 2:1 expectation below its LRO temperature, TN2. This strong temperature dependence confirms that the signals in the Ho compound are driven by genuine magnetic phase coexistence" (p. 5)

**Internal evidence.** Fig. 4 (no error bars) gives A1/A2 ≈ 0.7–3.1 below 10 K. It is also far from 2 at temperatures where no phase coexistence is reported: ≈ 0.3–0.8 at 25–46 K (only K1 order, C-002) and ≈ 1.0–1.7 at 50–100 K (paramagnetic). The "rule" fails everywhere, so its failure below TN2 cannot single out coexistence. The rule itself assumes that the two fit components map one-to-one onto the 24l and 12j sites and that site populations follow multiplicity. Neither is shown. Below TN2 about 75 % of the asymmetry is lost (B-04), so the fitted A1 and A2 there are what remains after the transverse part has dephased, not site fractions. The amplitudes are not uniquely determined (C-14). Error propagation into a ratio of two small amplitudes (≈ 2–3 % each below 8 K) is not done (P-4).

**Literature.** Phase coexistence below TN2 is established by neutron diffraction ([18], C-002). The ratio test adds nothing independent to it.

**Alternatives.** Fit covariance; site populations not proportional to multiplicity; the powder 2/3–1/3 split. Nothing excludes them.

**Standard practice.** A volume-fraction measurement (weak TF) or a site-resolved measurement, with uncertainties (P-3, P-21, P-24).

**Strongest reading.** The fitted amplitude ratio varies with temperature at all temperatures. Phase coexistence below TN2 is known from neutrons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-07
- **Basis:** paper: Fig. 4; Fig. 3a; C-002
- **Would settle it:** weak-TF volume fractions through TN2, and A1/A2 with propagated uncertainties.
- **Summary:** A1/A2 departs from 2:1 at every temperature, including the paramagnetic range, so its departure below TN2 cannot confirm coexistence.

### E-02: Gd A1/A2 ≈ 0.5 is a "perfect match" with 1:2

**Claim (verbatim).** "It drops smoothly and settles right around 0.5 below its magnetic ordering temperature of 14.5 K. This perfect match with the 1:2 geometric expectation confirms that the Gd compound behaves exactly as expected for a simple, homogeneous, and static magnetic ground state." (p. 5)

**Internal evidence.** The paper's own site calculation puts both Gd muon sites on the general 24l position (p. 9). Equal multiplicity gives a 1:1 expectation, not 1:2. The paper does not say where 1:2 comes from. For Gd, A1 and A2 are not site components but the exponential and Gaussian terms of Eq. (3), so no site ratio applies to them. Fig. 4 gives 0.43–0.46 at 5–10 K (read ± 0.02, no error bars), close to but below 0.5. If 1:2 is instead meant as the powder 1/3–2/3 split of a static state, it cannot apply either: ≈ 69 % of the asymmetry is lost below TN (Fig. 3c), so both fitted components lie in the surviving third (Phase 7).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-16 (one value per quantity throughout).

**Strongest reading.** Below 12 K the exponential-to-Gaussian amplitude ratio for Gd is ≈ 0.45 and nearly constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-05
- **Basis:** paper: p. 5; p. 9; Fig. 4; Eq. (3)
- **Would settle it:** a stated derivation of the expected ratio from the computed sites, and a fit in which components are assigned to sites.
- **Summary:** The paper's own calculation gives two 24l sites (1:1), and the Gd components are exponential vs Gaussian, not sites, so 1:2 has no basis.

### E-03: Ho muon sites and K1 dipolar fields

**Claim (verbatim).** "For the K1 phase (Ho = 4.952 µB, Ru = 0.524 µB), the algorithm identifies two stable muon stopping sites: ... (0.269, 0.356, 0.275) ... 24l ... 1678.3 G, and the second at (0.368, 0.272, 0.250) on the Wyckoff 12j position with a field of 1447.8 G." (p. 9)

**Internal evidence.** Coordinates and fields are given without uncertainty. The input crystal structure is not stated, nor is the moment direction or how K1 was implemented. The moments are called "saturation effective magnetic moments", but in [18] they are the 8.1 K refinement values; [18] calls the 8.1 K Ho moment "nearly saturated", but at 1.5 K the K1 moments are Ho 5.856 µB, Ru 0.574 µB (C-002), which would raise the fields by up to ≈ 18 %. Fig. 9b,c appear to show the same surface with the star at different points, and the stars sit on the high flank of the plotted "stability" surface, not in its trough, so the figure does not show the minima the caption describes. The MEOWN code is not available, and [35] (C-004) validates these two compounds only against this paper. It omits contact hyperfine fields.

**Literature.** C-002 (moments), C-004 (method).

**Alternatives.** Other sites (e.g. a different O-bonded site found by DFT+µ) with different fields.

**Standard practice.** DFT+µ cross-check for a new structure type; stated inputs (P-2, P-29).

**Strongest reading.** MEOWN, with stated moments, returns two O-bonded candidate sites with K1 dipolar fields of ≈ 1.4–1.7 kG.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 9; C-002; C-004
- **Would settle it:** the input structure and magnetic structure files and a DFT+µ comparison, or release of the code.
- **Summary:** The result cannot be checked: code unavailable, inputs unstated, no independent validation, moments not the saturation values claimed.

### E-04: K2 dipolar fields of 1273 G and 776.8 G

**Check.** As for E-03: the values cannot be checked without the code and the K2 magnetic structure as implemented. The K2 moments (Ho 4.127, Ru 1.105 µB) are the 8.1 K values of [18] (C-002), not saturation values (1.5 K: Ho 4.920, Ru 0.995 µB). The site coordinates are the same as for K1 because the site search is electrostatic and does not depend on the magnetic structure, which is consistent.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-002; C-004
- **Would settle it:** the K2 magnetic-structure input and the code, or an independent dipolar sum.
- **Summary:** K2 fields cannot be recomputed from what is given; the moments are 8.1 K values.

### E-05: Gd muon sites with "saturation moments of Gd = 7.94 µB and Ru = 1.7 µB"

**Claim (verbatim).** "For the isostructural Ba3GdRu2O9 compound, utilizing the saturation moments of Gd = 7.94 µB and Ru = 1.7 µB, the model also predicts two distinct stopping sites. Both are located at general 24l Wyckoff positions" (p. 9)

**Internal evidence.** For Gd3+ (S = 7/2, L = 0, g = 2) the saturation moment is gJ = 7.0 µB. 7.94 µB is the paramagnetic effective moment g√(J(J+1)) (calculation), so the Gd moment is overstated by 13 %. The source of Ru = 1.7 µB is not given. No magnetic structure for Ba3GdRu2O9 is cited or known (C-005: ordering "speculated"), and [35] (C-004) shows that the calculation used the Ho K1 vector, k1 = (0.5, 0, 0), for Gd. The paper does not say so. The site positions do not depend on these moments, since the site search is electrostatic.

**Literature.** C-004, C-005.

**Alternatives.** Not applicable.

**Standard practice.** State the assumed magnetic structure and moments with sources (P-16, P-29).

**Strongest reading.** MEOWN returns two 24l candidate sites for Gd. The dipolar fields at them rest on an assumed magnetic structure and a mislabelled moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-004; C-005
- **Would settle it:** state the assumed Gd magnetic structure and use gJ = 7 µB, or a neutron/RXS structure for the Gd compound.
- **Summary:** Two 24l sites are reported; 7.94 µB is the effective, not the saturation, moment, and the Gd magnetic structure is an unstated assumption.

### E-06: Large discrete Gd fields "align perfectly" with the Gaussian relaxation

**Claim (verbatim).** "This larger and more discrete field scale aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (p. 9)

**Internal evidence.** Static fields of 3247.9 and 5095.2 G correspond to precession at 44.0 and 69.1 MHz, γµB ≈ 277 and 434 µs⁻¹ (calculation). Such fields dephase the transverse polarization within the ISIS dead time, as seen in the ≈ 69 % lost asymmetry (Fig. 3c). They cannot produce the observed Gaussian with σ ≈ 0.13 µs⁻¹ (≈ 1.5 G width, Fig. 3d), which is three orders of magnitude smaller. The Ho fields (0.78–1.68 kG) are likewise unresolvable at ISIS, so the "discrete vs broad" contrast between two Gd fields and four Ho fields is not visible in either data set. The Gd fields also rest on an assumed magnetic structure (E-05).

**Literature.** C-001 (pulsed-source frequency limit; 1/3 tail).

**Alternatives.** Not applicable.

**Standard practice.** Compare calculated static fields with a measured static quantity (P-30).

**Strongest reading.** Calculated kG-scale static fields are consistent with the lost asymmetry below TN, not with the Gaussian.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-05, D-02
- **Basis:** paper: p. 9; Fig. 3c,d; C-001
- **Would settle it:** continuous-source ZF data on Ba3GdRu2O9 below 14.5 K to see whether precession at ≈ 40–70 MHz exists.
- **Summary:** Fields of 3–5 kG imply 277–434 µs⁻¹ dephasing, not a 0.13 µs⁻¹ Gaussian; they explain the lost asymmetry, not the Gaussian.

### E-07: Two sites (24l, 12j) explain the two components

**Claim (verbatim).** "The identification of multiple stopping sites with structural multiplicities 24l and 12j in the Ho compound naturally explains the baseline origin of the two-component exponential relaxation." (p. 9)

**Internal evidence.** Two inequivalent sites giving two relaxation channels is a plausible, ordinary explanation, and it is consistent with two components persisting into the paramagnetic regime (B-03). Its support is limited by the unvalidated site calculation (E-03) and by the absence of any check that the components follow the sites. The amplitude ratio does not follow the 2:1 multiplicity at any temperature (Fig. 4), and the Gd compound also has two sites but is fitted with a different functional form.

**Literature.** C-004 (method; no independent validation for this structure).

**Alternatives.** The powder 2/3–1/3 split in the ordered state; fit degeneracy.

**Standard practice.** P-29.

**Strongest reading.** Two inequivalent candidate sites are a plausible source of two relaxation channels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** E-03, B-01
- **Basis:** paper: p. 9; Fig. 4; C-004
- **Would settle it:** a site-resolved TF measurement in the paramagnetic state (two Knight shifts with amplitudes in the site ratio).
- **Summary:** Two sites are a plausible origin of two components, but the site-component mapping is untested and the amplitude ratio does not follow it.

### E-08: Dipolar fields in "excellent quantitative agreement" with Redfield Hloc

**Claim (verbatim).** "The calculated dipolar fields across the coexisting K1 and K2 domains span a broad range (from ∼ 776 G to ∼ 1678 G), providing excellent quantitative agreement with the dynamic root-mean-square local field (Hloc ∼ 1412–1488 G) extracted from our Redfield LF decoupling analysis." (p. 9)

**Internal evidence.** (1) The Hloc values are inconsistent with the paper's own fitted curves (C-08), which imply ≈ 40–70 G. (2) The two quantities differ in kind. The calculation gives static fields of an ordered structure. Hloc in Eq. (4) is the amplitude of a fluctuating field in the fast-fluctuation limit. Static kG fields would not relax the muon through Eq. (4); they dephase it (lost asymmetry). (3) Hloc at 50–60 K (paramagnetic, no K1 or K2 order) is given as 781–842 G, the same order as the ordered-state dipolar fields, so agreement in size does not single out the K1/K2 domains. (4) "Excellent agreement" between a range of 776–1678 G and 1412–1488 G is not quantified.

**Literature.** C-001.

**Alternatives.** Not applicable.

**Standard practice.** Compare calculated static fields with a measured static quantity (P-15, P-30).

**Strongest reading.** The calculated static fields and the tabulated Hloc are both of order 1 kG. The comparison carries no physical meaning, and the tabulated Hloc is internally inconsistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-08, E-03, E-04
- **Basis:** paper: p. 9; Table I; Eq. (4); Fig. 7; C-001
- **Would settle it:** compare the calculated fields with precession frequencies measured at a continuous source, and correct Table I.
- **Summary:** It compares static ordered-state fields with a fluctuating-field amplitude that is itself inconsistent with Fig. 7 and equally large in the paramagnet.

### E-09: Decoupling up to 46 K reflects coexisting K1 and K2 phases

**Claim (verbatim).** "the heavily distributed internal fields and the incomplete LF decoupling up to 46 K are direct microscopic consequences of muons sampling these coexisting K1 and K2 magnetic phases." (p. 9)

**Internal evidence.** The same page states that the two structures coexist "below TN2" (p. 9). Between 10 and 46 K only K1 is present ([18], C-002; [20], C-003). The incomplete decoupling at 30 K (Figs. 5c, 7c) cannot come from K1/K2 coexistence. The µSR data also show no sign of static K1 fields of the expected size between 10 and 46 K (B-09). Incomplete decoupling is also seen at 50 and 60 K (Figs. 5d,e), above both orderings.

**Literature.** C-002: "Below TN2 ... K1 ... and K2 ... indicating that two different magnetic phases coexist." C-003: k2 "emerges" below TN2.

**Alternatives.** Paramagnetic or K1-phase dynamics, and fields beyond the 3 kG maximum (C-04).

**Standard practice.** P-8, P-16.

**Strongest reading.** Below 10 K, muons sit in a sample in which K1 and K2 coexist (from neutrons).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-08, E-12
- **Basis:** paper: p. 9; Figs. 5c–e, 7c–e; C-002; C-003
- **Would settle it:** restrict the attribution to T < TN2, or show K2 correlations above 10 K.
- **Summary:** K2 coexists with K1 only below 10 K (the paper's own p. 9 and [18, 20]), yet the claim covers 10–46 K; decoupling is also incomplete above 46 K.

### E-10: Muon-site calculations confirm domain origin of the broad field distribution

**Claim (verbatim).** "Furthermore, machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites." (Abstract)

**Internal evidence.** (1) No broad field distribution is measured. ZF shows no precession and a lost fraction (B-04, B-06), and the only number offered as a field scale, Hloc, is inconsistent with the paper's own fits (C-08). (2) The calculation gives four static field values (776.8–1678.3 G) from two candidate sites and two neutron-refined structures (E-03, E-04). It cannot be checked (code unavailable, inputs unstated) and has no independent validation for this structure type (C-004). (3) The agreement offered is with Redfield Hloc (E-08, contradicted). The attribution extended to 46 K contradicts the coexistence range (E-09). (4) The same kind of calculation for Gd gives two discrete fields that are said to explain a narrow Gaussian (E-06, contradicted). This makes the logic that links calculated fields to measured relaxation inconsistent between the two compounds.

**Literature.** C-002 (coexistence below TN2); C-004 (method, validation for these compounds circular).

**Alternatives.** Below 10 K, a single-phase or two-phase static order with fields beyond the ISIS cutoff gives the same ZF data. Nothing in the calculation distinguishes these.

**Standard practice.** A muon-site calculation confirms a domain picture when calculated fields match resolved precession frequencies, or a measured lineshape, at known sites (P-29, P-30).

**Strongest reading.** Below TN2, with the neutron-refined K1 and K2 structures, the calculation gives static fields of ≈ 0.8–1.7 kG at two candidate sites. That is consistent with the loss of asymmetry at ISIS, but it neither measures nor confirms a field distribution or its domain origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-03, E-04, E-08, E-09
- **Basis:** paper: p. 9; Table I; Fig. 7; Fig. 3a; C-002; C-004
- **Would settle it:** continuous-source ZF precession data below 10 K compared with the calculated site fields, with a DFT+µ check of the sites.
- **Summary:** The calculation gives kG static fields at two candidate sites below TN2, consistent with lost asymmetry; the "confirmation" rests on a contradicted comparison and an unvalidated method.

### E-11: Machine-learning muon-site prediction is "novel and cutting-edge"

**Claim (verbatim).** "The integration of machine-learning-assisted algorithms for muon site prediction and internal field modelling represents a novel and cutting-edge approach in modern µSR spectroscopy." (p. 11)

**Internal evidence.** The paper cites only the authors' own method paper [35] and gives no comparison with other fast or machine-learned site-search approaches. [35] itself (C-004) describes earlier low-cost approaches (unperturbed electrostatic potential methods, AIRSS, muFinder) and calls DFT+µ the gold standard. "Novel and cutting-edge" is a value judgement that cannot be tested as written.

**Literature.** C-004.

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement names what is new compared with which prior methods.

**Strongest reading.** MEOWN is a recent method by the same group.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-004
- **Would settle it:** name the specific feature that is new compared with UEP/DFT+µ/MLIP site searches and show a benchmark.
- **Summary:** A value judgement with no comparison to prior site-search methods; it would be testable only against named alternatives.

### E-12: Neutron diffraction shows K1 and K2 coexisting below TN2

**Check.** [18] (C-002, full text): "Below TN2 ... K1 = (0.5 0 0) and K2 = (0.25 0.25 0), indicating that two different magnetic phases coexist." The citation is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The cited neutron study reports K1 and K2 coexisting below TN2, as stated.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 4 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-02 (D-03), E-10 (F-02 indirectly), E-09 (F-10)
- Registry changes made in this phase: none
