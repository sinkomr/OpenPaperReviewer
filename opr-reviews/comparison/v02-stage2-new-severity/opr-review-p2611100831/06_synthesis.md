# Review of "Pelletization Pressure Engineering of the Superconducting Properties of Fluorine-Doped PrFeAsO"

| | |
|---|---|
| Paper | arXiv:2611.10083, version v1 |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the journal version (DOI 10.1016/j.jallcom.2026.192424); the publisher page could not be opened |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Phase 7 | done by a separate agent (fresh context); see 07_verification.md |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary information (Sections A and B, Tables ZT1 to ZT3, Figs. Z1 to Z14) was not available, and the phase fractions, density table, onset criterion and the reproducibility figure are in it; claims that rest on it are marked as such.

## 1. Summary

The paper presses seven pellets of nominal PrFeAsO0.7F0.3 at 174 to 1131 MPa, releases the pressure, heats all of them in the same two-step schedule, and reports that the sample pressed at 870 MPa (S5) has the best overall superconducting properties (onset Tc 44.2 K, about 5 K above the lowest-pressure sample), with a lattice parameter a that falls and then rises, EDX-derived fluorine that rises with pressure, and deterioration at higher pressure. What holds: within this series the measured density, onset Tc, transition width and high-field effective Jc improve from 174 MPa to 870 MPa, the lattice, EDX and Raman values are as plotted, and the paper is careful to say that the effect is a processing correlation, not a pressure effect during phase formation. What does not: the series has one sample per pressure and no uncertainties, so S5 is not separated from S6; the decline at high pressure rests on one sample (S7); the fluorine explanation is not corroborated by Raman or by the S6 and S7 samples, and the c parameter is too scattered to test it; and the authors' earlier work on the same composition, pressed at about 20 MPa, reports an onset Tc of 48.3 K (arXiv version), above every sample here. The most important reason is that, without replicates, pressure cannot be told apart from sample-to-sample variation of the size of the effect.

**In plain language.** The authors made seven pellets of an iron-based superconductor, pressing the powder at seven different pressures before heating it. The sample pressed at an intermediate pressure was the best on most measures, and the very high-pressure sample was worse. The measurements are consistent with pressing mattering, but each pressure was tried once, so a chance difference between samples cannot be ruled out. An earlier batch from the same group, pressed more gently, did at least as well. The explanation in terms of fluorine content is a possibility that the data do not test.

## 2. What the paper establishes

- The samples are tetragonal P4/nmm Pr1111 with weak PrOF and FeAs lines (B-01, B-02), and the pressure was released before heating, so the effect is one of processing (A-02, F-06).
- The relative density rises from about 38 % at 174 MPa to about 54 % at 870 MPa and is 49 to 51 % at 1044 and 1131 MPa (C-01, Supported, Medium). The density method is standard and stated (A-04).
- Across the seven samples, onset Tc, transition width, Tcmag and the effective Jc at 6 T all show a maximum at S5 or a drop at S7, so the response is not monotonic (D-01, D-02, D-03, E-01, E-04, E-06). S5 has an onset Tc about 4.5 K above S1 and the highest effective Jc above about 3 T (E-04).
- The EDX-derived F values rise from about 0.12 to about 0.20 (B-06), the Raman modes shift by about 1 cm-1 (B-08), and the quoted earlier Hc2 and Hirr slopes from [6] match that source (D-06).
- Methods done well: the complete resistivity curves of all samples are shown (Fig. 5), all loops are summarized in one Jc figure (Fig. 8b), the same measurement procedure is applied to all samples, and the limits of EDX, of the Bean Jc and of the TAFF activation energy are stated in the text, with no Hc2(0) assigned from a 9 T window. The reversible background cancels in the loop width, so the 60 K subtraction does not affect the Jc comparison.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

**Replication and the size of the pressure effect (F-05, F-01, F-02, D-01; context in A-06).** Each pressure is a single sample, no quantity has an uncertainty, and the only reproducibility figure (Fig. Z8, normalized resistance of S5 and S7) was not supplied. S5 leads S6 by 0.7 K in onset Tc and 3.5 points in density; S6 leads at 0.5 T in Jc and in ZFC sharpness (Fig. 8a, 9c). The decline above S5 is clear only for S7 (Tc 37.7 K); S6 deteriorates in density, Tcmag and high-field Jc but not in transport Tc, width or a (F-02). The same group's earlier work on this composition, with pellets pressed at about 20 MPa (below the lowest pressure here), gives an onset of 48.3 K in the arXiv version, and the paper's own citation of it gives about 45 K; both are at or above the best sample here (44.1 K, Fig. 5c). So the Tc "enhancement" is relative to S1, and a batch difference of the size of the effect cannot be excluded. The two pressings (before and after the 550 C step, p. 6) are not separated either (A-03). What stands is the narrower claim that density and several properties rise with pressure within this series up to about 870 MPa. What would resolve it: duplicate samples at 20, 174, 870 and 1131 MPa from one batch, sealed and heated together.

**Lattice parameters and the fluorine explanation (B-04, B-07, F-03; B-05 is Minor).** The change of a is 0.003 Å over the series (error bars about 0.0004 Å), the series is not monotonic, V is two-level rather than steadily falling, and the increase above S6 is one sample (B-04). The c parameter scatters by 0.013 Å, more than a, in jumps far outside its plotted error bars, which shows that the formal errors understate the real scatter; no internal standard is mentioned. For F substitution the source cited, [8], shows that c contracts about five times more than a (about -0.5 Å per unit x), so a rise of x_act of 0.05 from S1 to S5 would shorten c by about 0.02 Å on that source, or about 0.013 Å on the nominal-to-actual mapping and c values of the group's earlier work [6]; Fig. 2d shows about -0.003 Å against a scatter of about 0.01 Å, so c neither supports nor excludes the F reading (B-05, F-03). The EDX F values include fluorine in PrOF (the paper says so) and are not a measure of the main phase; S6 and S7 have the highest x_act and a lower Tc. What stands: x_act, a and onset Tc change together from S1 to S5, compatible with more F in the main phase but not pointing to it. What would resolve it: WDS or another phase-specific F measurement, and Rietveld with an internal standard.

**Secondary-phase fractions (B-03, F-04, F-02).** The statements that PrOF is constant to S6 and increases at S7, and that FeAs rises slowly, rest on Fig. Z1 and Table ZT2, which were not supplied. In the main text only the stronger PrOF reflection of S7 can be seen (Fig. 2a). The proposal that fluorine moves into PrOF at high pressure (F-04) is untested; a mass balance shows that a few weight percent of PrOF could hold an amount of F comparable to the whole x_act range. What would resolve it: the supplementary figure and a bulk F analysis.

**Effective activation energy (D-07).** U0 is compared for S5 and S6 only. The Arrhenius windows cover rho/rho55K of 0.2 to 0.6-0.75, so they include the transition itself, whereas the method [C-006, C-007] applies well below Tc; the higher U0 of S5 follows from its higher-lying transition as much as from anything else. "Relatively large" has no reference. What would resolve it: the low-resistance tail for all samples, with uncertainties.

**The "order of magnitude" in Jc (E-05).** The plotted effective Jc of S5 is about twice that of S1 and S2 (peak 560 against 280 and 200 A/cm2; 6 T about 100 against 62 and 45), not ten times. The sentence reaches the larger factor by rounding the exponents. What would resolve it: a table of Jc values at stated fields.

## 4. Minor and cosmetic points

- A-03: the abstract does not say that the powder was re-pressed at the same pressure before the 950 C step.
- A-05: the sources for the framing sentence ([21], [22]) could not be read beyond abstract or record. B-10, E-08: [16] and [41] were opened in Phase 7 (arXiv versions); [16] reports an intermediate-pressure optimum in Sm1111 with small impurity changes and no direct F measurement, and [41] concerns PrFeAsO0.8F0.2, not 0.7/0.3.
- A-06: the cited benchmark "~45 K" is below the 48.3 K (x = 0.3) and 46 K (x = 0.35) transport onsets in [6] v1; Minor on its own, because the paper's conclusions do not use the number (the consequence for the pressure effect is in F-05).
- B-05: c varies more than a, with no trend, so the ab-plane remark is not supported; the expected c contraction is within the scatter.
- C-02: only S1, S5 and S7 are shown in the main text; the claim that S5 is the most compact rests on density.
- D-04: RRR is flat from S1 to S4 (3.4 to 3.7) and peaks at S5 (4.8); it does not rise steadily.
- D-05: the Hc2 points plotted in Fig. 6c do not appear to follow the stated 90 % of rho55K criterion (about 0.75 to 0.8 rho55K at 44.5 K in Fig. 6a); the slopes depend on it.
- D-08: the high-field exponents rest on three points with no uncertainty.
- D-09: the sentence about current paths in porous networks cites a theory of Pauli-limited critical fields [38], which does not support it (abstract-level check).
- E-02, E-03: in Fig. 8a the ZFC transition of S6 is sharper than that of S5, and S4 and S7 show a step near 13 K, against the text.
- F-07: Raman shifts of about 1 cm-1 at about two error bars, with no trend across the series.
- F-08: the remark on other iron-based superconductors has no evidence behind it.
- The text says Tcmag is "~1-2 K lower" than the transport Tc; Fig. 9b gives from -0.3 K (S7) to 3.5 K (S3).
- The Methods give a Raman range of 95 to 300 cm-1 and Fig. 4 shows 135 to 235 cm-1. Fig. 1 labels the axis "Sample Density (%)" and the caption says relative density.
- Reference records: [28] combines the title of Appl. Phys. Lett. 54, 763 (1989) with the journal details of Phys. Rev. Lett. 61, 1662 (1988); [30] lists the second author of the record as first author; [4] is dated 2020 (record 2021); the page for [15] is incomplete (article 214509).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- [6], opened in full text (arXiv v1): supports the optimal doping range and the Hc2 and Hirr slopes quoted (-6.3 and -1.3 T/K) and the Jc order of magnitude; reports 48.3 K onset at x = 0.3 for pellets pressed at about 20 MPa, against "~45 K" as cited; contains the lattice data used in B-05 and B-07 (A-06, D-06, E-08). The published version was not opened.
- [7], opened: supports F doping raising Tc up to x about 0.15, with WDS-measured fluorine and a solubility limit near 0.22; does not support a link between EDX-derived x_act and the Tc of this series.
- [8], opened: supports lattice contraction with F, and shows that c contracts much more than a (low-temperature neutron data); the paper's c data are too scattered to show or exclude this.
- [28]: both Palstra abstracts support the Arrhenius method; record mismatch noted.
- [38]: abstract shows it does not address the statement it is cited for.
- [30]: abstract supports EDS use on F-doped SmFeAsO, with XPS depth profiling to separate surface and bulk F.
- [16], opened (arXiv v1): reports an intermediate-pressure optimum and attributes lattice changes to F retention in Sm1111, with small changes in impurity phases. [41], opened (arXiv version): Jc of order 10^3 A/cm2 for PrFeAsO0.8F0.2. [21] (abstract) and [22] (record only): not read further. [33] and [39], abstracts: support the Raman assignment and the weak-link reading of two-step transitions.

## 7. Methods

Sound: the apparatus and heat schedule are fully described and the same for all samples; complete resistivity curves and all Jc curves are shown; the limits of EDX, the Bean Jc, the TAFF energy and the Raman shifts are stated by the paper. Gaps: no replicates (Topic 1), lattice parameters without an internal standard and with error bars that understate scatter (Topic 2), EDX F without stated standards (Topic 3), no uncertainty on density, Tc, DeltaT or Jc (Topics 4, 5, 7), Arrhenius windows that include the transition and criteria not as stated (Topic 6), and data available only on request (Topic 9). No verdict changed in Phase 5.

## 8. What would settle the open questions

1. Duplicate or triplicate samples at 20, 174, 696, 870, 1044 and 1131 MPa from one precursor batch, sealed and heated together, with the same characterization; this decides the replication question and the position of the optimum (the smallest set that would resolve F-05, F-01 and F-02).
2. The supplementary figures Z1, Z3, Z4, Z7, Z8 and Tables ZT2, ZT3 (phase fractions, lattice against x_act, Tc criterion, reproducibility, densities with dimensions).
3. Rietveld refinement with an internal standard and a refinement of a and c with realistic uncertainties.
4. A phase-specific F measurement (WDS with standards, or equivalent) on several samples.
5. A variation of only the first or only the second pressing (A-03).
6. TAFF analysis in the low-resistance tail for all samples, with stated criteria for Hc2 and Hirr and uncertainties.
7. A table of Jc values at fixed fields for all samples with dimensions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: a and V fall to about 900 MPa, then rise | established in part |
| B-06: EDX-derived F content rises with pressure | established |
| C-01: relative density maximum at S5 | established |
| D-01: onset Tc 44.2 K, about 5 K above the lowest-pressure sample | established |
| D-02: non-monotonic dependence of the superconducting response | established |
| D-03: a narrower transition for S5 | established |
| D-07: relatively large effective TAFF activation energy | established in part |
| E-04: favourable effective Jc at high field | established |
| F-01: S5 has the most favourable overall properties | established in part |
| F-02: deterioration at higher pressure with larger a, more secondary phase, lower density | established in part |
| F-03: increased F incorporation may have contributed to the Tc increase | established in part |
| F-05: pelletization pressure is a relevant processing parameter | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same precursor batch | 1 | Supported | none | Medium |
| A-02 | Pressure released before heating | 1 | Supported | none | High |
| A-03 | Design as described in the abstract | 1 | Partially Supported | Minor | Medium |
| A-04 | Relative density method | 1 | Supported | none | Medium |
| A-05 | Novelty framing, pelletization pressure alone | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Benchmark Tc for the composition | 1 | Partially Supported | Minor | Medium |
| B-01 | Tetragonal P4/nmm main phase | 1 | Supported | none | High |
| B-02 | Weak FeAs and PrOF reflections | 1 | Supported | none | High |
| B-03 | Secondary-phase fractions against pressure | 2 | Partially Supported | Major | Low |
| B-04 | Lattice parameters against pressure | 2 | Partially Supported | Major | Medium |
| B-05 | c parameter shows little variation | 1 | Partially Supported | Minor | Medium |
| B-06 | EDX-derived fluorine content rises with pressure | 2 | Supported | none | Medium |
| B-07 | a and V against x_act follow the earlier work | 2 | Partially Supported | Minor | Low |
| B-08 | Modest Raman variations | 1 | Supported | none | High |
| B-09 | Mode assignment | 1 | Supported | none | Medium |
| B-10 | Similar result in high-pressure synthesized Sm1111 | 1 | Partially Supported | Minor | Medium |
| C-01 | Density maximum at S5 | 1 | Supported | none | Medium |
| C-02 | S5 has the most compact microstructure | 1 | Partially Supported | Minor | Medium |
| C-03 | Phase assignment in BSE contrast | 1 | Supported | none | Medium |
| D-01 | Onset Tc of S5 and its increase over S1 | 2 | Supported | none | Medium |
| D-02 | Non-monotonic dependence | 2 | Supported | none | Medium |
| D-03 | Narrower transition | 1 | Supported | none | Medium |
| D-04 | RRR trend | 1 | Partially Supported | Minor | Medium |
| D-05 | Hc2 and Hirr slopes | 1 | Partially Supported | Minor | Medium |
| D-06 | Slopes compared with the earlier work | 1 | Supported | none | Medium |
| D-07 | Effective activation energy of S5 | 2 | Partially Supported | Major | Medium |
| D-08 | Field exponents | 1 | Partially Supported | Minor | Medium |
| D-09 | Porous-network current paths, cited to Maki | 1 | Unsupported | Minor | Medium |
| E-01 | Tcmag against pressure | 1 | Supported | none | Medium |
| E-02 | The magnetic transition of S5 is "more clearly defined" | 1 | Partially Supported | Minor | Medium |
| E-03 | Two-step feature absent for S3 to S7 | 1 | Partially Supported | Minor | Medium |
| E-04 | Favourable Jc at high field | 2 | Supported | none | Medium |
| E-05 | Order of magnitude higher Jc | 1 | Partially Supported | Major | Medium |
| E-06 | Jc of S6 at 0.5 T and of S5 at 6 T | 1 | Supported | none | High |
| E-07 | Jc of S7 | 1 | Supported | none | Medium |
| E-08 | Jc comparable to earlier values | 1 | Partially Supported | Minor | Medium |
| F-01 | S5 has the most favourable overall properties | 2 | Partially Supported | Major | Medium |
| F-02 | Deterioration at higher pressures | 2 | Partially Supported | Major | Medium |
| F-03 | Fluorine incorporation as a contributor to the Tc increase | 2 | Partially Supported | Major | Medium |
| F-04 | Fluorine moving into PrOF at high pressure | 2 | Unsupported | Minor | Medium |
| F-05 | Pelletization pressure as a relevant processing parameter | 2 | Partially Supported | Major | Medium |
| F-06 | A processing-property correlation, not an intrinsic pressure effect | 1 | Supported | none | Medium |
| F-07 | Raman as complementary evidence | 1 | Partially Supported | Minor | Medium |
| F-08 | Relevance to other iron-based superconductors | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [6] Singh et al., arXiv:2602.07481v1 (J. Alloys Compd. 1072, 188942) | full_text | confirmed |
| C-002 | [7] Rotundu et al., arXiv:0907.1308v1 (PRB 80, 144517) | full_text | confirmed |
| C-003 | [8] Zhao et al., arXiv:0807.4872v1 (PRB 78, 132504) | full_text | confirmed |
| C-004 | [22] Marconi et al., J. Alloys Compd. 579, 355 (2013) | metadata | unverified |
| C-005 | [21] Dong, Xu, Ma, Natl. Sci. Rev. 11, nwae122 (2024) | abstract | confirmed |
| C-006 | [28] Palstra et al., PRL 61, 1662 (1988) | abstract | confirmed |
| C-007 | [28] Palstra et al., APL 54, 763 (1989) | abstract | confirmed |
| C-008 | [38] Maki, Phys. Rev. 148, 362 (1966) | abstract | confirmed |
| C-009 | [30] Kaciulis, Mezzi et al., Surf. Interface Anal. 42, 692 (2010) | abstract | confirmed |
| C-010 | [41] Meena et al., arXiv:1308.3557v3 (J. Supercond. Nov. Magn. 27, 687) | full_text | confirmed |
| C-011 | [16] Azam et al., arXiv:2412.20837v1 (Ceram. Int. 51, 13734) | full_text | confirmed |
| C-012 | [33] Hadjiev et al., PRB 77, 220505 (2008) | abstract | confirmed |
| C-013 | [39] Singh et al., Supercond. Sci. Technol. 26, 105020 (2013) | abstract | confirmed |
| C-014 | [9] Iida, Hanisch, Yamamoto, Supercond. Sci. Technol. 33, 043001 (2020) | abstract | confirmed |
| C-015 | [34] Marini et al., EPL 84, 67013 (2008) | abstract | unverified |
| C-016 | [35] Zhang et al., J. Am. Chem. Soc. 132, 15223 (2010) | abstract | unverified |
| C-017 | [40] Singh et al., Supercond. Sci. Technol. 27, 085010 (2014) | abstract | unverified |
| C-018 | [27] Bean, Rev. Mod. Phys. 36, 31 (1964) | abstract | unverified |
| C-019 | [36] Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | abstract | unverified |
| C-020 | [29] Bhoi et al., Physica C 471, 258 (2011) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary information (Sections A and B, Tables ZT1 to ZT3, Figs. Z1 to Z14) was not available: the arXiv listing has no ancillary files, the arXiv source download is the PDF only, and the publisher's page could not be opened. Claims B-03, B-07, C-02 and the reproducibility of D-01 and F-05 are limited by this.
- Values were read from rendered figures at 100 to 250 dpi; the reading uncertainty is stated where used. The log-axis Jc readings are good to about 10 %.
- Of the 41 reference records looked up, 38 matched, 1 mismatched (first author of [30]) and 1 had to be checked by hand ([28]); full texts were opened in Phase 7 for [6], [7], [8], [16] and [41] (arXiv versions; [6] and [16] were read in v1 and the published versions may differ). Abstracts were opened for [9], [21], [28], [30], [33], [34], [35], [38], [39], [40], [27], [36]; [22] and [29] are record only.
- Sources left unverified (citation verification: partial): [22] (record only; A-05 and the novelty framing of F-05 rest on it), [29] (record only), and [34], [35], [40], [27], [36], whose abstracts do not contain the statement the review attaches to them (mode assignment, ZFC steps, the Bean formula, the WHH criterion; all marked as judgement in the review).
- Quantities such as "about -0.5 Å per unit x" for c are derived by this review from two data points in [8] (one at 175 K, one at 5 K), and "about -0.013 Å" from the c values of [6] read off its Fig. 1e; the sample-displacement estimate in B-04 is an order-of-magnitude estimate, not a value from the paper.
- Phase 7 was done by a separate agent with fresh context; its log is 07_verification.md.
