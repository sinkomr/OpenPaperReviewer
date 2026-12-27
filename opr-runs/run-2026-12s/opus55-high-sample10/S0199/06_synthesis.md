# Review of "Pronounced Site Preference in Cr-Doped Mn-Based M-Type Hexaferrites and Its Chemical Origins"

| | |
|---|---|
| Paper | arXiv:2609.37720, version v1 (submitted 29 Sep 2026; 36 pages including the Supplementary Information) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-22; v1 is the only version; no ancillary files) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Labels used below: statements of what the paper reports cite a page, figure or table. Numbers computed by this review are marked *calculation*; their derivations are in the Phase 3 blocks named. Interpretive judgements are marked *judgement*.

## 1. Summary

**What the paper reports.** The paper makes a Cr-substituted series of the Mn-based M-type hexaferrite KSb3Mn9O19, nominally x = 3.33–25 %. Its central claim is that Cr3+ strongly prefers the octahedral kagome (Mn3) site. It further claims that this preference is accompanied by growing vacancies on the tetrahedral Mn2 site and by Mn/Sb mixing on Sb2, and that crystal-field stabilization, Sb2–O bonding and tetrahedral strain together explain the selectivity. Finally, it reports magnetism much like the parent's, with a spin glass emerging at x = 25 %.

**What holds.** The series is single phase. Cr enters the lattice and contracts a. The refinements show real electron deficits on Mn2 and Sb2 that grow with x. The crystal-field argument favouring octahedral Cr3+ is standard and correctly computed. The magnetic and thermal data resemble the parent's.

**What does not hold.** None of the measurements can locate Cr or identify the species on each site:
- The refinement contains no Cr. Cr and Mn differ by one electron, and the Mn3 deficit is about twice what full Cr occupation of Mn3 could produce.
- The site preference rests on one qualitative STEM-EDS profile at one composition.
- The Cr content of every sample is assumed from the loading, although SEM-EDS was run.
- The assigned valences (Mn3+, Sb3+) leave the formula out of charge balance. They are also inconsistent with the measured μeff and with bond-valence sums.
- The bonding argument contradicts the paper's own placement of the larger Mn3+ on Sb2.
- The spin glass rests on a ≈0.4 K peak shift with no corroborating measurement.

**The single most important reason.** Site occupancy, vacancy and valence are inferred from X-ray electron counts that cannot distinguish the alternatives, without a measured composition or a contrast-sensitive probe.

**In plain language.** The authors replaced a small fraction of the manganese in a magnetic crystal with chromium and asked where the chromium atoms go. They conclude that chromium goes almost entirely to one particular kind of site, and they offer chemical reasons. Their X-ray method, however, can barely tell chromium from manganese. The electron-microscope evidence comes from one sample and is not quantified, and the actual chromium content of the samples was not reported. The direction of their conclusion is chemically plausible, but the data shown do not yet demonstrate it.

## 2. What the paper establishes

**Structure and composition.**
- *Phase purity and incorporation.* The PXRD patterns at all seven compositions show the parent's reflections and no visible impurity phase (A-01). Both PXRD and SCXRD show a monotonic contraction of a of ≈0.45 %, the size a smaller octahedral substituent predicts (A-02; *calculation* in the block). Cr is therefore incorporated (A-04), though how much is not known (I-2).
- *Refinement quality.* The six SCXRD refinements have R1 of 0.025–0.055 and report e.s.d.s (Table S1). HAADF images agree with the refined cell (C-01).
- *Mn2 deficit.* The Mn2 electron deficit grows with nominal x, from 7.1 to 14.3 % (Table S2; B-01, B-03). It correlates with Cr content where the parent shows none (D-07).
- *Sb2 deficit.* There is a Sb2 deficit that varies with x (B-04).
- *Local geometry.* The Sb2–O1 distance stays at ≈1.97 Å (D-04). The Mn2O4 tetrahedron approaches regularity in its bond-length ratio (D-08). Both values were recomputed from the coordinates (*calculation*).

**Mechanism.**
- *Crystal field.* The Cr3+ CFSE values are correct (D-02, *calculation*), and the textbook preference of d3 Cr3+ for octahedral sites applies here (D-03).
- *Ionic size.* The paper's own Shannon radii make Cr3+ and Mn3+ similar enough that size alone is a weak discriminator (D-01). The paper's statement that size alone cannot explain the distribution holds in part (F-04).

**Magnetism and heat capacity.**
- *Sign and size of the exchange.* θCW is ≈ −160 to −180 K across the series (E-03), the same strongly antiferromagnetic scale as the parent.
- *Field dependence.* M(H) at 2 K is similar for all compositions and shows no ferromagnetism (E-06).
- *Heat capacity.* The ΔSmag values are as plotted (E-12). Overall, the magnetism of the doped series resembles the parent's (E-16, headline).

**Shown in part.**
- The paper's description of the parent as having little cation disorder (F-06) is a statement about ref. [40] that this review could check only from its abstract [C-001].
- Several further claims hold in part; Appendix A lists them.

## 3. Main problems

### 3.1 Critical

No finding is Critical.

### 3.2 Major

#### I-1: The location of Cr is not measured with a probe that can see it (C-02, C-03, C-06)

**What is wrong.** The headline site preference (C-06) rests on two lines of evidence, and neither locates Cr.

**Evidence.**
- *SCXRD.* The refinement includes no Cr (Table S2). The paper argues that the small Mn3 deficit is what Cr would produce, since ZCr/ZMn = 0.96 (p. 6).
  - *Calculation (B-02).* Cr lowers the apparent occupancy of a Mn site by 0.04–0.05 per unit Cr fraction. Even if all nominal Cr sat on Mn3 (a Cr fraction of 1.5x there), the apparent deficit would be at most 0.002–0.019 across the series. The observed deficits (0.005–0.032, Table S4) are about twice that, by 1.5–3σ, at five of six compositions.
  - So the deficit needs vacancies or another species as well, and it cannot show where Cr is (B-02, Contradicted, Minor).
- *STEM-EDS.* Line profiles from two areas of one composition (nominal x = 10 %; Fig. 2a, S1) are presented as showing Cr "double peaks" at Mn3 (C-02) and no Cr at Mn2 (C-03).
  - In the enlarged figure, the Cr trace (≈2 at. %) modulates no more than its own noise. No uncertainties, raw counts or integration widths are given.
  - *Calculation (group C geometry; C-04).* From the Table S2 coordinates, Mn2 lies only ±0.49 Å from Sb2 along c. Mn2 and Sb2 therefore project as one feature, and the absence of Cr "at Mn2" sets no useful bound.
  - The Mn1 site is not examined.
- *Standard practice (Topic 2).* Atomic-column EDS needs channelling-aware quantification, with raw counts and error bars [C-008, record only].

**What would resolve it.**
- Refine Cr-containing models with Cr fixed at the measured content, and compare them by Hamilton test.
- Use a contrast-sensitive probe: neutron diffraction, where Cr and Mn scatter with opposite-sign lengths (values recalled, not checked), or anomalous diffraction at the Cr K edge.
- Give quantitative STEM-EDS: raw Cr-K counts with Poisson errors per column type, compared with simulated profiles for Cr-on-Mn3 and for a random distribution, at two or more compositions.

#### I-2: The assigned valences are not charge balanced, and the composition they rest on is assumed (A-08)

**What is wrong.** Both the composition and the valences on which the whole analysis rests are assumed rather than measured, and the assumed valences are inconsistent with three checks.

**Evidence.**
- *Composition (A-05, Minor; context for the valence check).* Every x is the loading composition. The paper argues that Cr2O3's high melting point preserves it (p. 5). SEM-EDS "to get the K:Sb:Mn:Cr ratio" was performed (p. 5), but no result is reported. The monotonic contraction of a (Fig. 1b, Table S1) shows that the Cr content rises with the loading, so the trend conclusions stand with x read as nominal; the charge balance and the per-Cr quantities need the measured content.
  - *Judgement, speculation on general Cr chemistry.* A plausible loss route is not addressed: oxidation to soluble alkali chromate in 60 % excess K2CO3 at 1200 °C, followed by the water wash.
- *Valence.* The paper calls Mn3+ and Sb3+ "proved" by XPS (p. 11, A-08). The XPS has single-component fits, no stated charge reference, and Sb 3d5/2 overlapping O 1s (Fig. S2). Against this assignment:
  - *Charge balance (calculation, A-08).* K+ + 3 Sb3+ + 9 Mn3+ gives +37 against −38. The refined site formulas give +35.6 to +36.4.
  - *Bond-valence sums (calculation, A-08).* With R0 values recalled from Brese & O'Keeffe [C-005, record only], the sums are Sb ≈ 5.3–5.5, Mn1 and Mn2 ≈ 1.8–2.0, and Mn3 ≈ 2.7.
  - *Magnetic moment (calculation, E-02).* μeff of 5.2–5.4 μB per (Mn+Cr) exceeds the Mn3+ spin-only value of 4.90 μB; the comparison follows [C-002].

  All three point to Sb5+, with Mn2+ on Mn1 and Mn2.
- *Consequences.* If Mn2+ is present on Mn1 and Mn2, the CFSE comparison (D-02, D-03) and the Mn3+/Cr3+ ionic-size arguments (D-01, D-06) must be redone. Every per-Cr quantity inherits the composition uncertainty.

**What would resolve it.**
- Report the SEM-EDS ratios already measured, and add ICP on the bulk powders. Measure the composition of the SCXRD crystals and of the lamella.
- Report BVS and charge balance for each refinement.
- Establish the valences with Mn 3s splitting and Sb 3d3/2 XPS, with a charge reference, or with Mn L-edge XAS or EELS.

#### I-3: The vacancies, the Sb2 mixing and their coupling to Cr are inferred, not distinguished from alternatives (C-07, C-08, F-02)

**What is wrong.** The refinements show where electrons are missing. They do not show what fills, or fails to fill, each site, or that Cr on Mn3 causes the changes elsewhere.

**Evidence.**
- *Mn2.* The Mn2 deficit is real (B-03). But a vacancy and a lighter substituent on Mn2 (Cr included) give the same electron count, and no alternative model was refined (C-07; Topic 1). The charge compensation for the vacancies is not addressed (I-2).
- *Sb2.* The Sb2 deficit is modelled as an Sb/"Mn4" mixture summing to 1. *Calculation (C-08):* an Sb-only occupancy of f ≈ 0.86 is electron-equivalent to the 26.7 % Mn reported at x = 25 %, and that vacancy model was not compared.
- *Consistency and reproducibility.* Table 2 and Table S4 disagree on the Mn2 occupancy at x = 6.67 % (0.880 against 0.904(6); B-03). Only one crystal per composition is implied.
- *Coupling.* The co-variation with nominal x is shown. That substitution "at one crystallographic site can induce" it (F-02) would require Cr's site to be known (I-1) and the composition measured (I-2).

**What would resolve it.**
- Refine and compare vacancy, mixed-occupancy and Cr-on-Mn2 models.
- Apply a composition constraint from measured stoichiometry.
- Use neutron or anomalous diffraction.
- Refine more than one crystal per composition.

#### I-4: The proposed mechanism goes beyond the evidence and partly contradicts the paper's own assignments (D-06, D-10, D-11, F-05)

**What is wrong.** Of the three proposed factors, only the crystal-field argument survives. The bonding argument conflicts with the paper's own site assignments, and the strain argument rests on a correlation.

**Evidence.**
- *Crystal field.* The crystal-field part is standard and correctly computed (D-02, D-03). *Calculation (D-03 block):* the relevant exchange energies, Cr3+ against the displaced Mn3+, are Oh −0.6, Td −0.18 and TBP +0.08 Δo. These favour Mn3, but Δo differs between sites and the valences on Mn1 and Mn2 are in doubt (I-2).
- *Bonding (D-06).* The argument is that the short Sb2–O bonds (≈1.97 Å) exclude Cr3+. By the paper's own radii, however, Mn3+ (0.645 Å) is larger than Cr3+ (0.615 Å), yet the paper places 27 % Mn3+ on Sb2. A size limit that admits Mn3+ cannot exclude Cr3+.
- *Strain (D-09, D-10).*
  - The strain argument rests on the near-linear relation of Δθ to Mn2 vacancy in Fig. 3c (R² = 0.977).
  - *Calculation (D-09).* σ(Δθ) ≈ ±0.37° from the O1 e.s.d. R² falls to 0.925 with the Table S4 value at x = 6.67 %, and to 0.68–0.90 without the unsourced x = 0 point.
  - Even if the correlation is real, both quantities depend on composition. The causal direction ("the increasing distortion of the Mn2@O4 tetrahedron destabilizes Mn3+ at this site, thereby promoting the Mn2-site vacancy formation", D-10) is not tested, for example by energetics or by a series in which distortion and vacancy vary independently.
- *Overall.* The mechanism is therefore proposed rather than evidenced (D-11, F-05).

**What would resolve it.**
- DFT or other site-substitution energies for Cr on Mn1, Mn2, Mn3 and Sb2, with relaxation and the correct valences.
- A test of the bonding argument that accounts for Mn on Sb2.
- Uncertainties on Fig. 3c.
- A comparison dopant with no CFSE preference (for example Ga3+ or Al3+), to separate crystal-field from size and strain effects.

#### I-5: The spin glass rests on a 0.4 K peak shift, and the heat capacity cannot support it (E-08, E-09, E-15, E-17)

**What is wrong.** The spin-glass claim rests on a single small peak shift. The frequency independence used to contrast x = 25 % with lower x conflicts with the SI, and the heat-capacity "support" in the abstract does not discriminate.

**Evidence.**
- *The peak shift at x = 25 %.* χ′AC shows a peak moving from ≈12.2 to ≈12.6 K over 100–9984 Hz (Fig. 4e, read ±0.2 K; data spacing ≈0.3 K).
  - *Calculation (E-09).* The Mydosh parameter is δTf ≈ 0.016 (range 0.008–0.024). That lies between canonical spin glasses (≈0.005) and superparamagnets (≈0.27) [C-003]: compatible with glassy dynamics, but not quantified by the paper.
  - No χ″, ZFC/FC bifurcation, memory, aging or dynamic-scaling fit is shown.
- *Lower compositions.* The text says x = 10 % and 16.7 % show "no frequency-dependent behavior" (E-08). Yet Fig. S4 shows χ′ falling with frequency at all temperatures for all three compositions, by ≈20–30 % at x = 10 % and 16.7 % and by more at x = 25 %. This points either to an instrumental phase or calibration effect or to glassiness at lower x.
- *Heat capacity (E-15, E-17).*
  - *Lattice subtraction.* The lattice term is a single Debye function fitted over 70–100 K, inside the correlated regime given |θCW| ≈ 170 K.
  - *Integration range.* ΔSmag is integrated only to ≈100 K. At x = 25 % its value (≈4.05 J/mol/K) lies within the series' scatter of 3.4–6.9 J/mol/K, which carries no uncertainty.
  - *Judgement.* A glass redistributes entropy rather than removing it, so a reduced ΔSmag is not specific to a glass.

**What would resolve it.**
- Fit the peak positions with uncertainties and give δTf.
- Show χ″ and the ZFC/FC curves.
- Carry out memory and aging tests.
- Demonstrate the AC phase calibration, explaining the amplitude drop in Fig. S4.
- Obtain the lattice Cp from a non-magnetic analogue, or a multi-mode fit to ≥ 300 K, and integrate ΔSmag to T ≫ |θCW|.

#### I-6: The general conclusions outrun one dopant in one host (F-01, F-03)

**What is wrong.** The abstract's statements go beyond what one dopant in one host can show.

**Evidence.**
- *F-01.* The abstract says the results "establish a chemical picture of cation site distribution and selection in M-type hexaferrites". The study covers one dopant (Cr3+), in one unusual Mn/Sb host, and its site assignment is not yet secured (I-1 to I-3).
- *F-03.* The abstract says the results establish coordination chemistry "as a route toward … controlling cation distribution" and provide "design principles". No control or prediction is demonstrated: no second dopant, and no case in which a predicted site was then tested.
- *Judgement.* The narrower lesson does hold in part: the octahedral preference of a d3 ion is consistent with the data here.

**What would resolve it.**
- Restate the conclusions at the scope of the evidence.
- Alternatively, test a prediction: choose a dopant whose site the proposed rules predict, such as a d0, d5 or d10 ion with no CFSE preference, and measure where it goes.

## 4. Minor and cosmetic points

**Composition.**
- A-05: The Cr content of every sample is taken from the loading; SEM-EDS was run but no ratio is reported (p. 5). The monotonic contraction of a shows that Cr content rises with the loading, so the trend conclusions stand with x read as nominal (Minor after the Phase 7 defence pass; see I-2 for its bearing on charge balance).

**Lattice parameters and refinements.**
- A-03: The "upturn" in c at low x appears only in SCXRD c, whose x = 0 point has no stated source. PXRD c is flat there (Fig. 1b).
- A-06: Agreement of the lattice-parameter trends between PXRD and SCXRD does not validate the occupancy refinements.
- A-07 (Cosmetic): On p. 6 the coordination of Mn2 and Mn3 is given as octahedral and tetrahedral, the reverse of p. 2, p. 9 and Fig. 1c.
- B-01: "Fully occupied within the standard deviations" holds for the sites that were refined. Mn1, Sb1, K and O were fixed at 1, so they were not tested.
- B-02: The Z-ratio argument does not "validate" the Mn3 deficit, which exceeds the maximum Cr could produce (*calculation*; see I-1).
- B-03: The x = 6.67 % Mn2 occupancy is 88.0 % in Table 2 and Fig. 2b but 0.904(6) in Tables S2 and S4.
- B-04: The non-monotonic Mn-on-Sb2 trend rests on one composition (the 6.67 % minimum) and carries no plotted uncertainty.
- B-05: Attributing the Sb2 deficit to Mn3+/Cr3+ substitution rather than to vacancies is untested (see I-3).

**STEM-EDS and formula.**
- C-04: The Mn peaks assigned to Sb2 are not separable from Mn2, which lies only ±0.49 Å away (*calculation*).
- C-05: "Asymmetric" peak heights are read without uncertainties, and the choice of groups is not explained.
- C-09: The site-specific formula puts 6x Cr per f.u. on Mn3, while the nominal formula has 9x.

**Mechanism.**
- D-05: The Cr3+–O range of 1.98–2.09 Å could not be checked: refs. [66]–[68] were reached only as records.
- D-09: The "surprisingly linear" Δθ relation depends on one inconsistent value and one unsourced point (*calculation*).
- F-04: That the distribution "cannot be explained by ionic size alone" holds in part. The radii are similar, but size is not tested as a variable.

**Magnetism and heat capacity.**
- E-01: The Curie–Weiss fit range is 100–300 K in the text but 200–300 K in the Fig. 4b caption. Starting at 100 K lies within the region where mean field fails, given |θCW| ≈ 170 K [C-002].
- E-02: The μeff drop with Cr is in the expected direction. Its absolute value exceeds Mn3+ spin-only (see I-2).
- E-04: The "sudden drop" in d(Mn3–Mn3) between 13.3 % and 16.7 % is 3.3 mÅ, about 1σ (*calculation*).
- E-05: Linking the θCW spike at 6.67 % to the Mn-on-Sb2 minimum rests on single points without uncertainties.
- E-07: Heat capacity alone cannot exclude canted antiferromagnetic or ferrimagnetic order.
- E-10: The absence of a λ-anomaly is shown. Broadened or weak transitions are not excluded.
- E-11: The Debye fit window of 70–100 K lies inside the correlated regime. Only one lattice model was tried.
- E-13: Entropy differences between compositions are read as differences in "fluctuations" without uncertainties.
- E-14: An entropy integrated only to 100 K, with |θCW| ≈ 170 K, is expected to fall below R ln(2S+1) whether or not order is present.

**Other.**
- F-06: The statement that the parent has suppressed cation disorder relies on ref. [40], which this review could check only from its abstract.
- Presentation:
  - wR2 is printed as "0.512" for x = 13.3 % (Table S1).
  - The SI link reads "xxxxxxx" (p. 14).
  - The p. 8 section heading refers to the "Mn2 site" while the text describes Mn3, and vice versa.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given (the run was automated; see `prompt.md`).

## 6. References

Of the paper's references, the five on the Phase 2 reading list were followed up (`04_references/`):

| Reference | Access | What it shows for its use in the paper |
|---|---|---|
| [40] Chen et al. 2025 | abstract only [C-001] | Supports in part: the abstract confirms Mn3+ (S = 2) frustrated sublattices in the parent. The XPS and occupancy details, and the claim of no disorder, could not be checked. |
| [65] Shannon & Prewitt 1970 | metadata only [C-004] | Could not access. The radii quoted are consistent with the 1976 table recalled by the reviewer [C-010], which is unverified. |
| [67] Kemei et al. 2013 | metadata only [C-011] | Record matches the citation; content could not be accessed. |
| [66] Lenaz et al. 2004; [68] Kochur et al. 2014 | metadata only [C-012, C-013] | Records found and matched in Phase 7; content not opened. D-05 is Cannot Evaluate as a result. |

Sources the review brought in (`04_references/sources_brought_in.md`):
- *Read in full.* Mugiraneza & Hallas 2022 [C-002], on the validity range of Curie–Weiss fits and spin-only moments. Sharma et al. 2017 [C-003], on Mydosh-parameter ranges, quoted at second hand.
- *Records only, unverified.* Brese & O'Keeffe [C-005]; Dunitz & Orgel [C-006] and McClure [C-007] on octahedral site preference; Kothleitner et al. [C-008] on atomic-resolution EDS; Biesinger et al. [C-009] on XPS of transition metals.

No Contradicted verdict rests only on an unverified source. A-08 rests on charge-balance arithmetic and Fig. 4b; D-06 on the paper's own radii; B-02 and C-09 on the paper's own tables.

## 7. Methods

Details are in `05_methods.md`.

- **Topic 1, SCXRD occupancy refinement.** The refinements are of good quality by their residuals. However, there is no Cr in any model, and alternative models with the same electron count were not compared.
- **Topic 2, STEM-EDS.** HAADF agrees with the cell. The line profiles are qualitative: one composition, no raw counts or uncertainties, and no channelling-aware quantification.
- **Topic 3, composition.** The series is single phase, and Cr is incorporated. The content is not measured, and the SEM-EDS results are unreported.
- **Topic 4, valence.** The XPS lacks a charge reference and diagnostic lines. The assumed valences are not charge balanced and disagree with BVS and μeff (*calculation*).
- **Topic 5, Curie–Weiss.** The procedure is consistent across the series, and the θCW scale is robust. The fit range is stated inconsistently, and no uncertainties or robustness test are given.
- **Topic 6, AC susceptibility.** The peak shift at x = 25 % is plausible but unquantified. The amplitude dependence in Fig. S4 is unexplained, and no corroborating measurement is reported.
- **Topic 7, heat capacity.** A single Debye function is fitted below |θCW|, and the entropy is integrated only to 100 K, so the entropy comparisons do not discriminate.
- **Topic 8, uncertainties.** E.s.d.s are reported for the refined parameters, and distances recomputed from the coordinates agree with the tables. Derived quantities carry no uncertainties, and single-point features are interpreted physically.
- **Topic 9, availability.** The SI is complete, and the coordinates are tabulated. There are no CIFs, no deposition numbers and no data statement.

## 8. What would settle the open questions

Most decisive first. Items marked ★ are the smallest set that would resolve the Major issues I-1 to I-3 on which the headline structural claims rest. No finding is Critical.

1. ★ Report the measured composition of each sample, of the SCXRD crystals and of the STEM lamella: the SEM-EDS already acquired, plus ICP on the bulk powders. This settles A-05 and gives every per-Cr quantity a correct denominator.
2. ★ Use a contrast-sensitive diffraction probe: neutron powder diffraction, where the Cr and Mn scattering lengths have opposite signs, or anomalous X-ray diffraction at the Cr K edge. Refine Cr on each site against vacancies and Sb2 mixing. This decides C-06, C-07 and C-08.
3. ★ Establish the valences with Mn L-edge XAS or EELS, or with Mn 3s and Sb 3d3/2 XPS against a charge reference. Report BVS and charge balance for every refined model. This decides A-08 and the inputs to D-01 to D-03.
4. Quantify the STEM-EDS: raw Cr-K counts with Poisson errors per column type, simulated profiles, a second composition, and the Mn1 column included.
5. Characterise the spin glass properly: χ″, ZFC/FC, memory and aging, fitted δTf and dynamic scaling, plus an explanation of the Fig. S4 amplitude drop.
6. Obtain a non-magnetic lattice reference, or Cp to ≥ 300 K, and integrate ΔSmag to T ≫ |θCW|.
7. Calculate site-substitution energies, for example by DFT, and test the mechanism with a dopant that has no CFSE preference.
8. Add uncertainties to Figs. 2b, 3c, 4b, 4c and 5c, with a CW fit-range robustness test, and correct the Table 2/S4 and coordination-number inconsistencies.
9. Deposit the CIFs and hkl files, and the raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-06: Cr3+ shows a pronounced preference for the Mn kagome sublattice | established in part |
| C-07: accompanied by evolving Mn vacancies on neighbouring sites | established in part |
| C-08: accompanied by evolving Mn3+/Sb3+ disorder on neighbouring sites | established in part |
| D-11: crystal-field effects, bonding and strain collectively govern the selectivity | established in part |
| E-16: magnetism of the doped compounds is similar to the parent's | established |
| E-09: a doping-induced spin-glass state at the highest Cr content | established in part |
| F-01: the results establish a chemical picture of cation distribution in M-type hexaferrites | established in part |
| F-02: substitution at one site induces coupled redistribution on neighbouring sublattices | established in part |

What each "in part" means:
- **C-06.** Direction plausible, preference not measured.
- **C-07.** The deficit is shown; its identity as vacancies is not.
- **C-08.** The deficit is shown; its identity as Mn3+ is not.
- **D-11.** The crystal-field factor is shown. The bonding factor contradicts the paper's own Mn-on-Sb2 assignment, and the strain factor rests on a correlation only.
- **E-09.** Glassy dynamics are suggested, not shown.
- **F-01.** A qualitative picture holds for one dopant in one host.
- **F-02.** Co-variation with x is shown; causation is not.

## Appendix A: Verdict for every claim

Tier: 1 routine, 2 substantial (no tier-3 claims). Severity "none" means the claim is Supported.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity by PXRD | 1 | Supported | none | Medium |
| A-02 | a contracts with x | 1 | Supported | none | High |
| A-03 | c upturn at low x | 1 | Partially Supported | Minor | Medium |
| A-04 | Cr incorporated | 1 | Supported | none | Medium |
| A-05 | Cr content equals the loading | 1 | Unsupported | Minor | High |
| A-06 | Lattice-parameter agreement validates refinements | 1 | Unsupported | Minor | High |
| A-07 | Coordination numbers of Mn2 and Mn3 | 1 | Contradicted | Cosmetic | High |
| A-08 | Single valence of Mn and Sb, Mn3+ throughout | 2 | Contradicted | Major | High |
| B-01 | Refined occupancies | 1 | Partially Supported | Minor | High |
| B-02 | Z ratio explains the Mn3 deficit | 2 | Contradicted | Minor | Medium |
| B-03 | Mn2 occupancy trend | 1 | Partially Supported | Minor | High |
| B-04 | Non-monotonic Mn on Sb2 | 1 | Partially Supported | Minor | Medium |
| B-05 | Sb2 deficit is Mn/Cr substitution, not vacancy | 2 | Partially Supported | Minor | Medium |
| C-01 | HAADF matches the cell | 1 | Supported | none | Medium |
| C-02 | Cr double peaks at the kagome positions | 2 | Unsupported | Major | Medium |
| C-03 | No Cr on Mn2 | 2 | Unsupported | Major | Medium |
| C-04 | Mn peak at Sb2 from EDS | 2 | Unsupported | Minor | Medium |
| C-05 | Asymmetric Mn2 peaks show vacancies | 2 | Unsupported | Minor | Medium |
| C-06 | Pronounced Cr preference for the kagome sublattice (headline) | 2 | Partially Supported | Major | Medium |
| C-07 | Evolving Mn vacancies (headline) | 2 | Partially Supported | Major | Medium |
| C-08 | Evolving Mn3+/Sb3+ disorder on Sb2 (headline) | 2 | Partially Supported | Major | Medium |
| C-09 | Site-specific formula | 1 | Contradicted | Minor | High |
| D-01 | Similar radii of Cr3+ and Mn3+ | 1 | Supported | none | Medium |
| D-02 | CFSE values | 1 | Supported | none | Medium |
| D-03 | CFSE favours the octahedral Mn3 site | 1 | Supported | none | Medium |
| D-04 | Sb2–O1 constant | 1 | Supported | none | High |
| D-05 | Cr3+–O range 1.98–2.09 Å | 1 | Cannot Evaluate | Minor | Low |
| D-06 | Short Sb2–O bonds exclude Cr3+ | 2 | Contradicted | Major | Medium |
| D-07 | Mn2 vacancies correlate with Cr | 1 | Supported | none | Medium |
| D-08 | d(Mn2–O1)/d(Mn2–O4) ratio | 1 | Supported | none | High |
| D-09 | Δθ linear in Mn2 vacancy | 2 | Partially Supported | Minor | High |
| D-10 | Strain causes Mn2 vacancies | 2 | Unsupported | Major | Medium |
| D-11 | Crystal field, bonding and strain govern the selectivity (headline) | 2 | Partially Supported | Major | Medium |
| E-01 | Curie–Weiss behaviour above ~100 K | 1 | Partially Supported | Minor | Medium |
| E-02 | μeff drop from Cr dilution | 1 | Partially Supported | Minor | Medium |
| E-03 | θCW ≈ −160 to −180 K | 1 | Supported | none | Medium |
| E-04 | d(Mn3–Mn3) drop and θCW | 2 | Unsupported | Minor | High |
| E-05 | θCW spike from low Mn on Sb2 | 2 | Unsupported | Minor | Medium |
| E-06 | M(H) similar, no ferromagnetism | 1 | Supported | none | Medium |
| E-07 | Heat capacity excludes canted AFM and ferrimagnetic order | 2 | Unsupported | Minor | Medium |
| E-08 | No frequency dependence at x = 10 % and 16.7 % | 1 | Partially Supported | Major | Medium |
| E-09 | Doping-induced spin glass at x = 25 % (headline) | 2 | Partially Supported | Major | Medium |
| E-10 | No λ-anomaly, no long-range order | 1 | Partially Supported | Minor | Medium |
| E-11 | Debye fit and deviations below 70 K | 1 | Partially Supported | Minor | Medium |
| E-12 | ΔSmag values | 1 | Supported | none | Medium |
| E-13 | Entropy extremes mean weakest and strongest fluctuations | 2 | Unsupported | Minor | Medium |
| E-14 | Entropy below R ln(2S+1) confirms no order | 1 | Unsupported | Minor | High |
| E-15 | Spin glass reduces the entropy at x = 25 % | 2 | Unsupported | Major | Medium |
| E-16 | Magnetism similar to the parent (headline) | 1 | Supported | none | Medium |
| E-17 | Heat capacity supports the spin glass | 2 | Unsupported | Major | Medium |
| F-01 | A chemical picture of cation distribution in M-type hexaferrites (headline) | 2 | Partially Supported | Major | Medium |
| F-02 | Substitution at one site induces coupled redistribution (headline) | 2 | Partially Supported | Major | Medium |
| F-03 | Coordination chemistry as a route to control and design principles | 2 | Partially Supported | Major | Medium |
| F-04 | Size alone cannot explain the distribution | 2 | Partially Supported | Minor | Medium |
| F-05 | Mechanistic evidence for cation distribution in a widely studied family | 2 | Partially Supported | Major | Medium |
| F-06 | The parent has suppressed cation disorder | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

Status after Phase 7 verification; `citations.json` is the record.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Adv. Mater. 2025 (paper's ref. [40]), doi:10.1002/adma.202417906 | abstract | confirmed |
| C-002 | Mugiraneza & Hallas, Commun. Phys. 5, 95 (2022), doi:10.1038/s42005-022-00853-y | full_text | confirmed |
| C-003 | Sharma, Yadav & Mukherjee, arXiv:1712.06388 (2017) | full_text | confirmed |
| C-004 | Shannon & Prewitt, Acta Cryst. B 26, 1046 (1970) (paper's ref. [65]), doi:10.1107/S0567740870003576 | metadata | unverified |
| C-005 | Brese & O'Keeffe, Acta Cryst. B 47, 192 (1991), doi:10.1107/S0108768190011041 | metadata | unverified |
| C-006 | Dunitz & Orgel, J. Phys. Chem. Solids 3, 318 (1957), doi:10.1016/0022-3697(57)90035-5 | metadata | unverified |
| C-007 | McClure, J. Phys. Chem. Solids 3, 311 (1957), doi:10.1016/0022-3697(57)90034-3 | metadata | unverified |
| C-008 | Kothleitner et al., PRL 112, 085501 (2014), doi:10.1103/PhysRevLett.112.085501 | metadata | unverified |
| C-009 | Biesinger et al., Appl. Surf. Sci. 257, 2717 (2011), doi:10.1016/j.apsusc.2010.10.051 | metadata | unverified |
| C-010 | Shannon, Acta Cryst. A 32, 751 (1976), doi:10.1107/S0567739476001551 | metadata | unverified |
| C-011 | Kemei et al., JPCM 25, 326001 (2013) (paper's ref. [67]), doi:10.1088/0953-8984/25/32/326001 | metadata | unverified |
| C-012 | Lenaz et al., Phys. Chem. Minerals 31, 633 (2004) (paper's ref. [66]), doi:10.1007/s00269-004-0420-0 | metadata | unverified |
| C-013 | Kochur et al., J. Electron Spectrosc. Relat. Phenom. 195, 208 (2014) (paper's ref. [68]), doi:10.1016/j.elspec.2014.07.010 | metadata | unverified |

## Appendix C: Limits of this review

**Sources not reached.**
- Ref. [40], the parent compound paper, was read only as an abstract. Its full text, CIF and XPS details were not reached; the publisher host was refused by the network proxy. Statements about the parent (B-05, D-07, E-08, F-06) rest on the paper's description and that abstract.
- The IUCr hosts were refused, so Shannon's radii, Brese & O'Keeffe's R0 values and Shannon & Prewitt were not opened. The bond-valence sums (A-08) and the radii beyond those the paper itself quotes use recalled parameters and are unverified.
- Mydosh's monograph was not opened. The δTf ranges are quoted at second hand from [C-003].
- Refs. [66]–[68] were reached only as records [C-012, C-011, C-013]. The textbook tetrahedral and trigonal-bipyramidal orbital energies and the neutron scattering lengths are recalled values.

**Data not available.** No CIFs, hkl files or raw data are available. Values read from figures (Fig. 1b, 2a, 2b, 4b, 4c, 4e, 5c, S4) carry the reading uncertainties stated in `00_extraction.md`. All calculations use the tabulated coordinates and e.s.d.s.

**Checks not possible.**
- The paper's text was extracted with pdftotext. Symbols (Δ, χ, λ, θ) and hyphenated line breaks make some verbatim matches approximate; Phase 7 was asked to hand-check them (see `07_verification.md`).
- No independent re-refinement was possible, and no simulation of STEM-EDS profiles or calculation of substitution energies was made.

**Human check.** None. The review was run as an automated batch row; no person checked it.
