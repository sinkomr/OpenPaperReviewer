# Review of "Pelletization Pressure Engineering of the Superconducting Properties of Fluorine-Doped PrFeAsO"

| | |
|---|---|
| Paper | arXiv:2611.10083, version v1 |
| Notices on the paper | none found (arXiv abstract page and Crossref record checked on 2026-12-17; the published version, J. Alloys Compd. 1087 (2026) 192424, could not be opened) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Verification | Phase 7 done by a separate agent (fresh context, same model and effort), 2026-12-17; see 07_verification.md |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presses seven pellets of one PrFeAsO0.7F0.3 powder batch at 174 to 1131 MPa, gives all seven the same two-step anneal, and reports that the specimen pressed at 870 MPa (S5) has the best combination of onset Tc (44.0 K), transition width, density, RRR and high-field effective critical current density, and that properties get worse at higher pressure. The data show that S5 is the best of the seven specimens measured, and that the highest-pressure specimen (S7, 1131 MPa) is clearly worse. They do not show that pressure is the cause, because there is one specimen per pressure, no replicate scatter is given, the paper itself says the lattice-parameter changes may be comparable to their uncertainties, and the group's own earlier pellet of the same nominal composition, pressed at about 20 MPa, reached a higher Tc (48.3 K, C-001). Several specific statements also disagree with the paper's own figures, for example the claim that the Jc of S5 is "an order of magnitude" above S1 and S2 (the figures give a factor of 1.4 to 3; E-04, a Minor correction). The single most important reason is the missing replication: the claim that pressure is "established" as a processing parameter (F-04) and that 870 MPa is the most favourable pressure (F-02) rest on one specimen per pressure.

**In plain language.** The authors made seven small pellets of an iron-based superconductor, squeezing each with a different force before baking it. One of them, squeezed with a middle force, turned out to be the best on several measures. That may be because of the squeezing, but with only one pellet per force it could equally be ordinary sample-to-sample variation, and a pellet from an earlier batch of the same group that was squeezed far less did better still. A few statements in the text, such as the size of the current-carrying improvement, are larger than the authors' own plots show.

## 2. What the paper establishes

- The sample series is well controlled in composition and heat treatment: one mixed batch split into seven portions (A-01) and no pressure applied during heating (A-03). The thermal schedule is the same for all (A-02, in part).
- The main phase is tetragonal P4/nmm in all seven samples with minor PrOF and FeAs (B-01). The a lattice parameter falls by 0.0017 A (about 6 times its error bar) from S1 to S5 and by 0.0022 A (about 7 times) to S6 and is highest at S7 (B-03, in part).
- Density peaks at S5 (B-05), and the backscatter images agree that S5 is the most compact and S7 has more pores (B-06 to B-08). The densities are given without uncertainty.
- EDX gives an increasing fluorine indicator with pressure (C-01), which the paper itself labels as a comparative indicator.
- Raman positions vary only by 1 to 2 cm^-1, which the paper correctly calls modest (C-03).
- S5 has the highest onset Tc of the seven (about 44.0 K against 39.5 K for S1; D-01), a narrow transition shared with S3 and S6 (D-05), the highest magnetic Tc (E-01), and a high-field Jc at 5 K that is the highest of the seven above about 4 T (E-07). S6 is slightly better at 0.5 T (E-08). Its low-field Jc is within a factor of 2 of the earlier reports [6] (x = 0.3) and [41] (x = 0.2) (E-06, in part). In the vortex analysis S5 has a higher U0 than S6 (D-12) and the Hirr slopes are comparable to [6] (D-11).
- Taken together, S5 is the best of the seven specimens (F-01), and the paper rightly says that the individual contributions of composition, density and connectivity cannot be separated (F-07) and that the result is a correlation between processing and properties (F-05, in part).

## 3. Main problems

### 3.1 Critical

None. No headline claim is Unsupported or Contradicted.

### 3.2 Major

**M1. Pressure as the cause rests on one specimen per pressure (F-02, F-03, F-04; B-03; D-02).** Claims involved: that 870 MPa is the most favourable pressure, that properties deteriorate above it, that pressure is "established" as a relevant processing parameter, and that a and V decrease up to about 900 MPa. What is wrong: there is one specimen per pressure and the paper gives no estimate of specimen-to-specimen scatter. Neighbouring pressures differ non-monotonically (Tc onset drops by 1.3 K from S3 to S4; S5 and S6 differ by 0.6 K), and the step from S6 to S7, only 87 MPa, lowers Tc by 5.7 K. The deterioration holds for S7 only, since S6 has the smallest a and Tc close to S5 (F-03). The earlier pellet of the same group and nominal composition, pressed at about 20 MPa, had Tc onset 48.3 K and magnetic onset 46.1 K, above every sample here (C-001). Evidence: Figs. 2, 5, 9; ref. [6]. The supplement's reproducibility test for S5 and S7 (Supp., p. 18) was not supplied (D-14). Would resolve it: replicate syntheses at several pressures, including a pressure near 20 MPa, with the specimen-to-specimen scatter reported (Section 8, item 1).

**M2. Lattice trend and its attribution (B-03, B-04, C-02, F-06).** The text describes a and V as decreasing "up to an intermediate-pressure range (~900 MPa)". The figures show the minimum of a at 1044 MPa (S6), and V is non-monotonic (dips at S3 and S5 to S6, back to the S1 value at S4). The paper itself says the changes "may be comparable to the uncertainties". The statement that the variation is "more pronounced in the ab plane than along c" is contradicted by Fig. 2c, d: c varies about 0.15% and a about 0.07% (B-04, Minor). The EDX-derived fluorine content changes by about 0.08, about four times what the lattice change implies from the contraction in [6], and the EDX indicator falls from S1 to S3 while Tc rises (D-04). Rank correlations that I computed from values read off the figures: Tc against -a 0.96 over seven samples, Tc against density 0.71, Tc against EDX x_act 0.04. So the lattice parameter, not the EDX indicator, tracks Tc, and the fluorine reading (F-06, C-02) is a hypothesis. Would resolve it: an independent measure of fluorine (WDS or similar, as used in [7], C-002), and lattice parameters from a common internal standard (Section 8, items 2 and 3).

## 4. Minor and cosmetic points

- E-04, E-05 (Jc statements larger than the figures): the text says S5's Jc is "approximately an order of magnitude higher" than S1 and S2 and "of the order of 10^3 A/cm^2". Figs. 8b and 9c show factors of 1.4 to 3 over S1 and S2, a peak for S5 of about 550 A/cm^2 and about 100 A/cm^2 at 6 T. The 10^3 values belong to S6 (about 1600) and S3 (about 700). The order-of-magnitude statement is Contradicted (E-04) and E-05 is Partially Supported; both are Minor, because the headline high-field claim (E-07) stands at about 100 A/cm^2, a factor of 1.3 to 2.3 above the others, and the ranking (F-01) does not rest on the factor of ten. The Phase 7 check re-rated E-04 from Major to Minor on this ground.
- E-06: the comparison with earlier Jc values names x = 0.3 for both [6] and [41], but [41] is for x = 0.2 and reports fields up to 0.7 T only.
- A-02: the second step re-presses the reground powder at the pressure under study, and the grouping of samples into furnace runs is not stated.
- A-04, A-05: the claimed distinctness and the gap in the literature rest on [21] and [22], reached only as an abstract and as metadata, and on a literature search that is not reported. Cannot Evaluate.
- A-06: the quoted Tc range is 1 to 3 K below what [6] reports (48.3 K at x = 0.3).
- B-02, D-14: the PrOF fractions and the S5/S7 reproducibility check are only in the supplement, which was not supplied. Cannot Evaluate.
- C-04, C-05: the As(A1g) Raman "trend" is a single step at S1, Fe(B1g) rises by about 1 cm^-1, and reading these as a changed chemical environment is Unsupported (C-05, Minor). The shifts [6] implies for this change in F (about 1 cm^-1) are the size of the scatter, so the Raman data can neither show nor exclude a change.
- D-02, D-06: Tc rises to S5 but S4 dips by 1.3 K; RRR is flat at 3.4 to 3.7 for S1 to S4, higher only at S5.
- D-08: the resistivity discussion lists every possible factor without analysis, and rho does not follow density (S7 has the lowest rho at 48.5% density). Unsupported (Minor).
- D-10: Fig. 6c Hc2 points lie where rho/rho55K is about 0.75 to 0.8, not at the stated 0.9; the slopes (-14.9 and -14.2 T/K) are 2.3 times the -6.3 T/K in [6]. S6's Hc2(0 T) (about 45.6 K) is above S5's (about 44.5 K).
- D-13: the high-field U0 exponent rests on three points (7, 8, 9 T), the fit window is not disclosed, and U0 exists for S5 and S6 only.
- E-02: Tc,mag is 1.4 to 3.5 K below the transport Tc for six samples and about zero for S7, not "1-2 K".
- E-03: the text says the two-step transition is absent for S3 to S7; Fig. 8a shows it for S7. Contradicted (Minor).
- F-08: S3, S4 and S7 do not follow density; the cited sources [31] and [8] could not be confirmed to support the statement.
- Abstract and Fig. 2f call EDX values the "actual fluorine content", while the text calls them a comparative indicator (C-01).
- Reference records: [28] has the title of Appl. Phys. Lett. 54, 763 (1989) with the journal details of Phys. Rev. Lett. 61, 1662 (1988); [30] has first author Kaciulis, not Mezzi; [4] has a wrong year; [15] and [26] have truncated page ranges.
- Data are "available upon request"; no repository.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ten references were read to the depth given in Appendix B (04_references/).

- Supports its use: [6] (full text) supports the optimal region, the Raman assignment, the Hirr slope, and the heat schedule (A-06 in part, C-06, D-11); [41] (full text) reports Jc of about 10^3 A/cm^2 up to 0.7 T for x = 0.2, not x = 0.3 as the paper's sentence says (E-06, in part).
- Does not support the way it is cited, or only in part: [7] (full text) uses WDS for every sample and gives no room-temperature a(x), so it does not support the lattice-contraction citation; the fluorine calibration in [7] is a reason for caution about EDX-only values.
- Record problems: [28] (title and journal do not match; both Crossref records identified) and [30] (first author).
- Do not support the statement they are cited for: [31] and [8] (full text of the arXiv versions, opened in Phase 7) do not discuss density or intergrain connectivity (F-08); [8] does support the lattice-contraction statement for F doping.
- Could not be confirmed (abstract or metadata only): [21] (abstract only), [22], [38]. For [38] (Maki, Pauli paramagnetism) the title does not obviously fit the sentence it supports (porous current paths), but the text was not opened, so no finding is made. A-04 and the use of [38] therefore stay marked as resting on unverified sources.
- Citation verification of the review's own sources was done in Phase 7 and is `partial`: C-006, C-007, C-009, C-010, C-011, C-013, C-014, C-015 and C-016 remain unverified (record or metadata only); none of the statements that rest on them carries a Contradicted verdict or a Critical severity. See 07_verification.md and citations.json.

## 7. Methods

See 05_methods.md. In brief: the single batch and common anneal are sound design for isolating pressure, but replication, run grouping and uncertainty on Tc, density, RRR, Jc and U0 are absent (Topics 1, 9). Rietveld lattice parameters come from Cu Ka laboratory patterns without a stated internal standard, and the effects are close to what the group's earlier data show as scatter (Topic 2). EDX on a light element in porous pellets is a trend indicator only and is not tied to a second method (Topic 3). Density has no uncertainty or green-density value (Topic 4). Hc2 and U0 analyses use a different criterion from the stated one and undisclosed windows, and cover two samples (Topic 5). Jc follows Bean's formula, is described as effective, and is unreplicated (Topic 6). Raman was acquired at several locations with low power, which suits its modest conclusion (Topic 7). The comparison with the same group's earlier paper favours the trend; the earlier sample is better on every shared metric (Topic 8). The supplement was not available (Topic 10). No verdict changed after Phase 5.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 together are the smallest set that would resolve the Major problems on causality (M1, M2); item 4 resolves the Jc points (E-04, E-05).

1. Replicate specimens (at least three independently pressed and annealed per pressure, from separate runs) at a low (about 20 MPa), a middle and a high pressure, with the scatter of Tc, Delta T, density and Jc reported.
2. A second, independent fluorine measurement on the same samples (WDS or XPS on polished sections).
3. Lattice parameters from patterns collected with an internal standard, with the within-pressure scatter of a, c and V.
4. The raw M-H loops, specimen volumes and a stated uncertainty for all seven samples; correction of the Jc factors in the text.
5. Hc2 and Hirr extracted at the stated criteria, with fit windows and uncertainties for U0, for more than two samples.
6. The supplement and a data repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: a and V decrease with pressure up to about 900 MPa, then increase | established in part (a falls by about 0.002 A to S5-S6 and rises at S7; V is non-monotonic, minimum of a at 1044 MPa) |
| B-05: relative density peaks at S5 | established (no uncertainty given) |
| C-01: EDX-derived fluorine content rises with pressure | established as a comparative indicator, as the paper says |
| C-03: modest Raman variations | established |
| D-01: Tc onset 44.2 K, about 5 K above the lowest-pressure sample | established for these two specimens |
| D-05: narrower transition for S5 | established (S3 and S6 are equally narrow) |
| E-07: favourable effective Jc at high field | established (about 100 A/cm^2 at 6 T) |
| F-01: S5 has the most favourable overall properties of the seven | established |
| F-02: 870 MPa is the most favourable pelletization pressure | established in part (one specimen per pressure; a lower-pressure earlier sample reached 48.3 K) |
| F-03: deterioration at higher pressures | established in part (S7 only; S6 close to S5) |
| F-04: pelletization pressure established as a relevant processing parameter | established in part (consistent pattern, but no replicates) |

No recommendation is given, as none was asked for.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same precursor batch | 1 | Supported |  | Medium |
| A-02 | Identical two-step process | 1 | Partially Supported | Minor | Medium |
| A-03 | Room-temperature pelletization only | 1 | Supported |  | High |
| A-04 | A distinct approach [21, 22] | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Gap in the literature | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Optimal doped region and Tc from [6] | 1 | Partially Supported | Minor | High |
| B-01 | Tetragonal P4/nmm main phase | 1 | Supported |  | Medium |
| B-02 | PrOF constant up to S6, larger at S7 | 2 | Cannot Evaluate | Minor | Low |
| B-03 | Lattice parameter a and volume V against pressure | 2 | Partially Supported | Major | Medium |
| B-04 | Variation more pronounced in the ab plane than along c | 1 | Contradicted | Minor | Medium |
| B-05 | Relative density peaks at S5 | 2 | Supported |  | Medium |
| B-06 | S5 has the most compact microstructure | 1 | Supported |  | Medium |
| B-07 | S7 has more pores and secondary-phase regions | 1 | Supported |  | Medium |
| B-08 | Backscatter contrast assignment | 1 | Supported |  | Medium |
| C-01 | EDX-derived fluorine content rises with pressure | 2 | Supported |  | Medium |
| C-02 | Fluorine incorporation favored up to about 900 MPa | 2 | Partially Supported | Minor | Medium |
| C-03 | Modest Raman variations | 1 | Supported |  | Medium |
| C-04 | Slight increase of Fe B1g and As A1g with pressure | 1 | Partially Supported | Minor | Medium |
| C-05 | Raman as evidence of changed chemical environment | 2 | Unsupported | Minor | Medium |
| C-06 | Raman mode assignment | 1 | Supported |  | Medium |
| D-01 | Tc onset 44.2 K, about 5 K above the lowest-pressure sample | 2 | Supported |  | Medium |
| D-02 | Tc rises from S1 to S5 | 2 | Partially Supported | Minor | Medium |
| D-03 | Tc of S6 and S7 | 1 | Supported |  | High |
| D-04 | Tc coincides with x_act, lattice contraction and density | 2 | Partially Supported | Minor | Medium |
| D-05 | Narrower transition for S5 | 2 | Supported |  | Medium |
| D-06 | RRR rises from S1 to S5 | 1 | Partially Supported | Minor | Medium |
| D-07 | Non-monotonic absolute resistivity | 1 | Supported |  | High |
| D-08 | Resistivity reflects combined effects | 1 | Unsupported | Minor | Medium |
| D-09 | Why S5 and S6 were chosen for magnetotransport | 1 | Supported |  | High |
| D-10 | Hc2 slopes of about -14.9 and -14.2 T/K | 2 | Partially Supported | Minor | Medium |
| D-11 | Hirr slopes comparable to [6] | 1 | Supported |  | Medium |
| D-12 | S5 has higher U0 than S6 | 2 | Supported |  | Medium |
| D-13 | Two field regimes of U0 | 2 | Partially Supported | Minor | Medium |
| D-14 | Reproducibility of S5 and S7 | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Tc,mag peaks at S5 | 1 | Supported |  | Medium |
| E-02 | Tc,mag about 1-2 K below transport Tc | 1 | Partially Supported | Minor | High |
| E-03 | Two-step transition absent for S3-S7 | 1 | Contradicted | Minor | Medium |
| E-04 | Jc of S5 an order of magnitude above S1 and S2 | 2 | Contradicted | Minor | High |
| E-05 | Maximum Jc of S5 of order 10^3 A/cm^2 | 2 | Partially Supported | Minor | Medium |
| E-06 | Comparable to previous reports | 2 | Partially Supported | Minor | Medium |
| E-07 | Favorable effective Jc at high field | 2 | Supported |  | Medium |
| E-08 | S6 best at 0.5 T, S5 at 6 T | 1 | Supported |  | Medium |
| F-01 | S5 has the most favorable overall properties among the seven samples | 2 | Supported |  | Medium |
| F-02 | 870 MPa is the most favorable pelletization pressure | 2 | Partially Supported | Major | Medium |
| F-03 | Deterioration at higher pressures | 2 | Partially Supported | Major | Medium |
| F-04 | Pelletization pressure established as a relevant processing parameter | 2 | Partially Supported | Major | Medium |
| F-05 | A processing-property correlation, not an intrinsic effect | 2 | Partially Supported | Minor | Medium |
| F-06 | Fluorine incorporation may have contributed to the Tc enhancement | 2 | Partially Supported | Minor | Medium |
| F-07 | Contributions cannot be separated | 1 | Supported |  | High |
| F-08 | Density and connectivity may contribute to superconductivity | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [6] Singh et al., J. Alloys Compd. 1072, 188942 (2026); arXiv:2602.07481 | full text (arXiv version) | confirmed; used for A-06, C-02, D-10, D-11, E-06, F-02, F-06 |
| C-002 | [7] Rotundu et al., Phys. Rev. B 80, 144517 (2009); arXiv:0907.1308 | full text (arXiv version) | confirmed; reports no room-temperature a(x); WDS fluorine calibration |
| C-003 | [41] Meena et al., J. Supercond. Nov. Magn. 27, 687 (2014); arXiv:1308.3557 | full text (arXiv version) | confirmed; Jc about 10^3 A/cm^2 for x = 0.2 |
| C-004 | [31] Bhoi et al., Physica C 468, 2275 (2008); arXiv:0807.3833 | full text (arXiv version, read in Phase 7) | confirmed; does not address density or connectivity |
| C-005 | [8] Zhao et al., Phys. Rev. B 78, 132504 (2008); arXiv:0807.4872 | full text (arXiv version, read in Phase 7) | confirmed; supports lattice contraction with F, not density or connectivity |
| C-006 | [38] Maki, Phys. Rev. 148, 362 (1966) | metadata only | unverified; fit to its sentence not checked |
| C-007 | [28] Palstra et al. (Phys. Rev. Lett. 61, 1662 (1988) / Appl. Phys. Lett. 54, 763 (1989)) | metadata only | unverified; the two Crossref records show that title and journal details belong to different papers |
| C-008 | [21] Dong, Xu, Ma, Natl. Sci. Rev. 11, nwae122 (2024) | abstract | confirmed for what it describes; whether its text supports the paper's sentence is not decided |
| C-009 | [22] Marconi et al., J. Alloys Compd. 579, 355 (2013) | metadata only | unverified; support not checked |
| C-010 | [30] Kaciulis, Mezzi et al., Surf. Interface Anal. 42, 692 (2010) | metadata only | unverified; record shows first author Kaciulis |
| C-011 | Bean, Rev. Mod. Phys. 36, 31 (1964) [27] | metadata only | unverified; used for the Jc formula |
| C-012 | Iida et al., Supercond. Sci. Technol. 33, 043001 (2020) [9]; arXiv:2003.09146 | full text (arXiv version) | corrected; no longer cited for the granular-Jc caveat |
| C-013 | McCusker et al., J. Appl. Cryst. 32, 36 (1999) | metadata only | unverified; Rietveld reporting practice (judgement) |
| C-014 | [4] Singh and Sturza, Crystals 12, 20 (2020) | metadata only | unverified; record shows December 2021 |
| C-015 | [15] Zhigadlo et al., Phys. Rev. B 86, 214509 (2012) | metadata only | unverified; the paper gives page "214" |
| C-016 | [26] Azam et al., J. Am. Ceram. Soc. 107, 6806 (2024) | metadata only | unverified; the paper gives page "680" |

## Appendix C: Limits of this review

- The supplementary information (Sections A and B, Tables ZT1 to ZT3, Figs. Z1 to Z14) was not supplied and could not be fetched. The arXiv page lists no ancillary files and the publisher page returned HTTP 403. Claims that depend on it (B-02, D-14, and parts of B-03, D-01, D-05, E-07) are limited accordingly. The published version was not reviewed.
- Figure values in 00_extraction.md and the rank correlations in this review were read off the figures by eye and computed from those readings. They are approximate (about 0.5 percentage points for density, about 0.2 K for Tc, 15% for Jc).
- References [21] (abstract), [22], [38], [28], [30], Bean and McCusker were reached by abstract or metadata only. Open-access publisher hosts (pure.rug.nl, journals.iucr.org, pmc.ncbi.nlm.nih.gov) were not reachable from this environment.
- Citation verification (Phase 7) was done by a separate agent and is `partial`; see 07_verification.md.
- The review used web access for the paper's arXiv page, Crossref, Semantic Scholar, OpenAlex and arXiv full texts of references.
- Single AI reviewer, no human check.
