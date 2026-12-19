# Review of "Pelletization Pressure Engineering of the Superconducting Properties of Fluorine-Doped PrFeAsO"

| | |
|---|---|
| Paper | arXiv:2611.10083 v1 (journal reference given on the arXiv page: J. Alloys Compd. 1087 (2026) 192424) |
| Notices on the paper | none found in the arXiv listing or the Crossref record; the publisher page could not be reached, so the journal's own notices were not checked |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (3 of 20 outside sources unverified: C-009, C-015, C-018; see Appendix B) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplementary Information (Sections A and B, Tables ZT1-ZT3, Figs Z1-Z14) was not supplied, and claims that rest on it are marked as such.

## 1. Summary

The paper presses PrFeAsO0.7F0.3 precursor powder at seven pressures (174-1131 MPa), gives every pellet the same two-step Ta-tube synthesis, and reports that relative density, Tc, transition width, residual resistivity ratio, upper-critical-field slope and effective critical current density all vary non-monotonically, with the best values at 870 MPa (S5; Tc,onset 44.2 K against 39.6 K at the lowest pressure). The measured trends are real in the sense that the figures show them, and the paper is explicit that pressure acts through the final density, microstructure and phase assemblage, not during phase formation. What does not hold is how far the series can be pushed: there is one pellet per pressure and no replicate, the powder is reground and re-pressed at the same pressure before the final anneal, the same group's earlier sample of the same nominal composition pressed at about 20 MPa has a higher Tc (48.3 K), and the fluorine and lattice indicators that are used to suggest a compositional cause are small, are not specific to the main phase, and track relative density as well as Tc. The single most important reason is the missing replication, which leaves a 4.6 K gain between S1 and S5 indistinguishable from preparation-to-preparation variation.

**In plain language.** The authors made seven nearly identical iron-based superconductor pellets that differed only in how hard the powder was squeezed before baking. The squeezing pressure clearly changed how dense the pellets were, and the middle pressure gave the best superconducting transition in this set. But each pressure was tried only once, and an earlier pellet from the same laboratory, squeezed far more gently, did better, so the set alone cannot show that pressure is what drives the differences. The suggestion that extra fluorine in the crystal explains the gain is plausible but is not measured directly.

## 2. What the paper establishes

- **Design and processing (A-01 to A-05).** The series design, single batch, pressure release and the numbers taken from Ref. [6] (Tc about 45 K at the optimal region; C-001) match the paper's own description and the cited source.
- **Structure (B-01).** The main phase indexes to tetragonal P4/nmm with PrOF and FeAs as secondary phases; Fig. 2 includes a full refinement for S5 with a stated fit.
- **Density (B-05).** Relative density rises from about 38 % to about 54 % at S5 and falls at higher pressure (Fig. 1). The measurement is geometric and has no stated uncertainty, but the 17-point change is large.
- **Composition and Raman (C-01, C-02).** The EDX-derived F value rises as stated, and the paper treats it as a comparative indicator only. The Raman variation is modest, as stated.
- **Zero-field transport (D-01 to D-03).** Tc,onset of 44.2 K for S5, the non-monotonic dependence on pressure, and the narrow transition at S5 are shown in Fig. 5 and agree with the text; the full resistivity curves are plotted, so the quoted values can be checked against the data.
- **Magnetotransport (E-01 to E-03).** The Hc2 slopes of 14.9 and 14.2 T/K agree with Fig. 6c within about 20 % reading uncertainty; the 6.3 T/K quoted for Ref. [6] matches that source (C-001); and S6 has the lower Hirr slope.
- **Magnetic response (F-05, F-07).** S5 has the highest effective Jc at 4-8 T and S7 sits near the bottom with S1, S2 and S4, in the paper's labelled figure (the margin is modest; see 3.3).
- **Interpretive framing (G-02).** The paper says the results show a processing-structure-composition-property correlation and not an intrinsic pressure effect during phase formation. This follows from the design (A-03) and is stated plainly.
- **Disclosure within the paper.** The limits on EDX (cannot separate F in Pr1111 from F in PrOF), on the inability to separate density, microstructure, phase composition and xact (p. 26), and on "effective" Jc are stated in the main text and are not overstated in the methods.

## 3. Main problems

### 3.1 Critical

None. No headline claim was judged Unsupported or Contradicted.

### 3.2 Major

**M1. The pressure dependence rests on one pellet per pressure, and the paper's earlier lower-pressure sample outperforms it (G-03, D-06, B-07; Methods topic 1; C-001).** The pressure-dependence claim is established within a single series with extrema near 870 MPa. No replicate pellets or second batch appear in the main text; the only reproducibility check is Supplementary Fig. Z8, not supplied. Because the powder is reground and re-pressed at the same pressure before the 950 C step (pp. 5-6), the "initial pelletization" pressure is not the only pressing, and green densities are not given. Ref. [6], pressed at about 200 bar (20 MPa) with the same route and nominal x = 0.30, reports Tc,onset 48.3 K, transition width about 3.5 K, RRR about 6 and an Hc2 slope of 6.3 T/K, against 44.2 K, 2.6 K, 4.8 and 14.9 T/K for S5. The two routes also differ in mixing time (10-15 min there, about 45 min here) and die size, so the comparison cannot isolate pressure. Either pressure has no net benefit at this composition, or those other differences matter, or preparation-to-preparation variation of about 4 K in Tc,onset is as large as the 4.6 K S1-to-S5 gain; the series cannot say which. Resolving it requires independent pellets and at least two batches at several pressures, including one near 20 MPa.

**M2. "870 MPa" is not resolved from 1044 MPa, and "high-pressure deterioration" rests on one sample (D-06, B-07).** S5 leads on Tc,onset, magnetic onset, density, RRR and Jc at 4-8 T, but S6 (1044 MPa) is within 0.8 K in Tc,onset and 0.1 K in width, has the steepest ZFC transition and the higher Jc at 0.5 T; the Hc2 and TAFF comparison covers only S5 and S6. The three coincidences claimed for the deterioration (larger a, more secondary phase, lower density) occur together only for S7; for S6 the lattice parameter a is the smallest of the series. A figure of merit and replicates at 870, 1044 and 1131 MPa would settle these.

**M3. The lattice trend is at the edge of what the data resolve (B-04; Methods topic 3; C-007, C-014).** a falls by about 0.0016-0.0021 A from S1 to S5-S6 (roughly 3-4 esd) and rises by about 0.003 A at S7; V zigzags by about 0.2 A^3, about five times its propagated esd, so no V decrease stands out from the scatter; the lowest a is at S6 (1044 MPa) but S5 and S6 are not separated, which fits the "~900 MPa" of the Abstract only loosely. The main text (p. 10) says the changes "may be comparable to the uncertainties", which the Abstract and Conclusion do not. Replicate refinements with a shared internal standard and Table ZT2 are needed.

### 3.3 Minor findings, and a caveat, that bear on the Major ones

- **G-01** (Supported as a hedged possibility): the fluorine inference is not a measurement of F in the main phase (Methods topic 4; C-002, C-007, C-013). The EDX-derived xact, the lattice parameter a and the Raman frequencies move in the direction expected for more F between S1 and S5, but EDX of a porous surface is an average that includes PrOF, xact tracks relative density over S1-S5 (r about 0.96), and over all seven samples Tc,onset and xact are uncorrelated (r about 0.06). The paper says so itself (pp. 11, 26, 28) and words the Conclusion as "may have contributed", so the claim as written holds and these points are caveats, not a finding against it. WDS or XPS on S1, S5 and S7 with a fluorine mass balance, and a density-matched pair at different F, would test the possibility.
- **F-04** (Unsupported, Minor): the statement that the magnetic improvement "primarily reflects composition" has no composition information behind it in the magnetic data; the paper elsewhere says causes cannot be separated.
- **F-06** (Partially Supported): the Abstract-level description of Jc as of order 10^3 A/cm^2 and "about ten times" S1 and S2 is not what Figs 8b and 9c show: the peak of S5 is about 550 A/cm^2 and the ratio to S1 and S2 is 1.4-3. Density scaling (Methods topic 2) removes much of the difference between S5 and S1 or S3.
- **E-06** (Unsupported, Minor): Ref. [38] (Maki) is on Pauli-limited Hc2 theory and does not support the sentence on current paths in a porous network (C-003, abstract level only).

## 4. Minor and cosmetic points

- B-02 and B-03 (Cannot Evaluate, Minor): phase fractions of PrOF and FeAs rest wholly on Supplementary Fig. Z1.
- B-06: S5 "most compact microstructure" is a qualitative image comparison of three of the seven samples in the main text.
- B-08, C-03, D-04, D-05, E-04, E-05, E-07, F-01, F-02, F-03, G-04, G-05: each is partly supported; the missing step is stated in the block (for example a ZFC transition of S6 that is sharper than S5's; two-regime exponents with no uncertainty; fit windows at 20-60 % of the normal-state resistivity).
- Hc2 slopes of about 15 T/K, with the WHH formula, would give about 456 T, about five times the Pauli limit; the paper does not quote an Hc2(0), which is the appropriate choice.
- The FC curves are large and differ widely between samples (S2 about -0.40, S7 about -0.57, S3 to S6 near zero, normalised) and S7 shows a large positive normal-state signal; the main text does not discuss these.
- Text and figures disagree in places: "5-6 K" for the Tc gain against 4.6 K read from Fig. 5c.
- Reference list: Ref. [28] prints the title and authors of Appl. Phys. Lett. 54, 763 (1989) under a Phys. Rev. Lett. 61, 1662 (1988) record; Ref. [30] lists Mezzi as first author where the record has Kaciulis; refs [4], [15], [26] and [34] have page or year differences (Cosmetic).
- Data are "available upon request"; the Supplement is not in the arXiv ancillary files (P-1).

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Eight references were opened in depth (04_references/); Phase 7 corrected two of the descriptions (C-007: the temperatures of the two lattice parameters; C-008: the fluorine-loss statement).

- **Supports in part:** [6] (C-001, full text of arXiv version; benchmark for A-04, E-02, D-01 and G-03: it supports the quoted numbers and also gives the higher-Tc 20 MPa comparison); [7] (C-002, full text; actual F by WDS, optimum near x = 0.15 and Tc 47 K, solubility limit about 0.22; context for C-01 and G-01); [16] (C-008, full text); [8] (C-007, full text; supports the sign and size of the F-induced lattice contraction, not a density effect).
- **Does not support:** [38] (C-003, abstract; the Maki paper is about Pauli-limited Hc2, not porous-network current paths); [31] (C-006, full text; Bhoi 2008 does not support the density and connectivity statement attached to it).
- **Supports (abstract level):** [28] (C-004, C-005; the abstracts of both works describe the Arrhenius form with a field-dependent activation energy, but the printed citation matches neither record exactly: title and five authors are those of Appl. Phys. Lett. 54, 763, the journal and page are those of Phys. Rev. Lett. 61, 1662).
- **Could not access:** [22] (C-009, metadata only).
- **Not deep-dived:** [21] (C-019, abstract), [29] (C-010, full text), [30] (C-011, abstract; first-author mismatch) and [41] (C-018, record only; its Jc comparison is unchecked). Ref. [37] was dropped from the review (C-012, removed): no claim in it relies on that source.

## 7. Methods

- **Design and replication (topic 1):** gap; one pellet per pressure and no reference at about 20 MPa; no mass-loss or sealed-tube data.
- **Density and microstructure (topic 2):** gap, mild; geometric density without stated uncertainty; the S5 versus S6 ordering is small; large porosity limits comparisons.
- **XRD and Rietveld (topic 3):** gap; the formal esd understates sample-to-sample scatter; Fig. 2a and the S5 refinement are sound for the phase identification.
- **EDX fluorine (topic 4):** gap; usable as a comparative indicator, as the paper says, not as evidence of F in Pr1111 (C-013).
- **Raman (topic 5):** sound for the modest variation claimed; too small to carry the interpretation.
- **Resistivity, Hc2, Hirr and TAFF (topic 6):** the zero-field curves are shown in full and agree with the text; gaps in the Hc2 criterion, the slope reading uncertainty and the Arrhenius windows, applied only to S5 and S6.
- **Magnetization (topic 7):** gap; normalised ZFC/FC hides large differences in FC response; Jc is labelled effective and is not claimed as pinning.
- **Cross-technique consistency (topic 8):** mixed; the paper says what it cannot separate; text and figures differ in a few places.
- **Availability (topic 9):** gap; supplementary material and data not supplied.
- The checklist close-out (P-1 to P-30) is in 05_methods.md: two items comply (P-16, P-18), one is mixed (P-30), and the rest depart or lack detail; no verdict changed in Phase 5.

## 8. What would settle the open questions

The smallest set that would resolve the Major findings (M1, M2) comes first.

1. Two or more independent pellets per pressure, at several pressures (including near 20 MPa and at 870, 1044, 1131 MPa), from at least two batches, with green and post-anneal density and mass loss for each (M1, M2).
2. A stated figure of merit for "most favourable" (M2).
3. Replicate Rietveld refinements with a shared internal standard, and Table ZT2 (M3).
4. WDS or XPS fluorine determination on S1, S5 and S7, a fluorine mass balance, and a density-matched pair at different F content (to test the fluorine possibility behind G-01).
5. The Supplementary Information, and absolute magnetization with masses and volume fractions, loops for all seven samples, and Jc per solid volume (F-05, F-06).
6. Arrhenius fits over a stated low-resistivity window for all seven samples, with uncertainties on U0 (E-04, E-07).
7. A table of S5 beside the Ref. [6] sample for Tc, width, RRR, Hc2 slope and Jc, with the preparation differences stated (G-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: a and V fall to about 900 MPa, then rise | established in part |
| B-05: relative density peaks at S5 | established |
| B-07: high-pressure deterioration coincides with larger a, more secondary phase, lower density | established in part |
| C-01: EDX-derived fluorine content rises with pressure | established |
| C-02: Raman shows only modest variation | established |
| D-01: Tc,onset of 44.2 K, about 5 K above the lowest-pressure sample | established |
| D-02: non-monotonic dependence of the superconducting response | established |
| D-03: a narrower transition at 870 MPa | established |
| D-06: S5 has the most favourable overall superconducting properties | established in part |
| F-05: favourable effective Jc at high fields | established |
| G-01: increased fluorine incorporation may have contributed to the Tc enhancement | established as a hedged possibility |
| G-02: a processing-structure-composition-property correlation, not an intrinsic pressure effect | established |
| G-03: the findings establish pelletization pressure as a relevant processing parameter | established in part |

No recommendation in a journal's terms was requested.

## Appendix A: Verdict for every claim

Counts: 42 claims; 19 Supported, 19 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate. 13 are headline claims. Severities: 4 Major, 19 Minor.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pressure range, release and identical schedule | 1 | Supported | none | High |
| A-02 | One precursor batch | 1 | Supported | none | Medium |
| A-03 | Pressure released; none during heat treatment | 1 | Supported | none | Medium |
| A-04 | Optimal region and Tc of about 45 K from Ref. [6] | 1 | Supported | none | Medium |
| A-05 | Pressure as the principal intentionally varied parameter | 1 | Supported | none | High |
| B-01 | Tetragonal P4/nmm main phase | 1 | Supported | none | High |
| B-02 | PrOF fraction constant to S6, slight rise at S7 | 2 | Cannot Evaluate | Minor | Medium |
| B-03 | FeAs fraction rises with pressure | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | a and V fall to about 900 MPa, then rise | 2 | Partially Supported | Major | Medium |
| B-05 | Relative density peaks at S5 | 2 | Supported | none | Medium |
| B-06 | S5 has the most compact microstructure | 1 | Partially Supported | Minor | Medium |
| B-07 | High-pressure deterioration coincides with larger a, more secondary phase, lower density | 2 | Partially Supported | Major | Medium |
| B-08 | Density and intergrain connectivity may contribute [31, 8] | 1 | Partially Supported | Minor | Medium |
| C-01 | EDX-derived fluorine content rises with pressure | 2 | Supported | none | Medium |
| C-02 | Raman shows only modest variation | 1 | Supported | none | High |
| C-03 | Fe B1g and As A1g frequencies rise slightly toward intermediate pressure | 1 | Partially Supported | Minor | Medium |
| C-04 | Falls in a and V accompany a rise in xact for S1-S5 | 2 | Partially Supported | Minor | Medium |
| D-01 | Tc,onset of 44.2 K, about 5 K above the lowest-pressure sample | 2 | Supported | none | Medium |
| D-02 | Non-monotonic dependence of the superconducting response | 2 | Supported | none | Medium |
| D-03 | A narrower transition at 870 MPa | 1 | Supported | none | Medium |
| D-04 | Narrowing from S1 toward S5 | 1 | Partially Supported | Minor | Medium |
| D-05 | RRR rises from S1 toward S5 | 1 | Partially Supported | Minor | Medium |
| D-06 | S5 has the most favourable overall superconducting properties | 2 | Partially Supported | Major | Medium |
| E-01 | Initial Hc2 slopes of -14.9 and -14.2 T/K | 2 | Supported | none | Medium |
| E-02 | Slopes are much larger than the 6.3 T/K of Ref. [6] | 1 | Supported | none | High |
| E-03 | S6 has the lower Hirr slope | 1 | Supported | none | Medium |
| E-04 | Relatively large effective TAFF activation energy for S5 | 2 | Partially Supported | Minor | Medium |
| E-05 | Two field regimes, eta1 about 0.48 and eta2 about 0.79 | 2 | Partially Supported | Minor | Medium |
| E-06 | Heterogeneity may disrupt current paths in a porous network [38] | 1 | Unsupported | Minor | Medium |
| E-07 | Activation energy from the thermally activated regime by Arrhenius analysis [28] | 1 | Partially Supported | Minor | Medium |
| F-01 | Magnetic transition temperature rises to S5 and falls | 1 | Partially Supported | Minor | Medium |
| F-02 | Two-step feature absent for S3-S7 | 1 | Partially Supported | Minor | Medium |
| F-03 | A more clearly defined magnetic transition for S5 | 1 | Partially Supported | Minor | Medium |
| F-04 | The magnetic improvement primarily reflects composition | 2 | Unsupported | Minor | Medium |
| F-05 | Favourable effective Jc at high fields | 2 | Supported | none | Medium |
| F-06 | Jc of S5 of order 10^3 A/cm^2, about ten times S1 and S2 | 2 | Partially Supported | Minor | High |
| F-07 | S7 has strongly suppressed Jc | 1 | Supported | none | High |
| G-01 | Increased fluorine incorporation may have contributed to the Tc enhancement | 2 | Supported | none | Medium |
| G-02 | A processing-structure-composition-property correlation, not an intrinsic pressure effect | 1 | Supported | none | Medium |
| G-03 | The findings establish pelletization pressure as a relevant processing parameter | 2 | Partially Supported | Major | Medium |
| G-04 | An important parameter for tailoring Tc, with potential relevance to other iron-based superconductors | 1 | Partially Supported | Minor | Medium |
| G-05 | Beyond about 1000 MPa more F may sit in PrOF | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

Statuses were set in Phase 7 from the sources as opened there; the full record is `citations.json`. Counts: 15 confirmed, 2 corrected, 1 removed, 3 unverified.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Singh et al., Ref. [6], J. Alloys Compd. 1072, 188942 (2026); read as arXiv:2602.07481 | full text (arXiv version) | confirmed |
| C-002 | Rotundu et al., Ref. [7], arXiv:0907.1308 | full text | confirmed |
| C-003 | Maki, Ref. [38] | abstract | confirmed |
| C-004 | Palstra et al., Phys. Rev. Lett. 61, 1662 (1988), one of two records behind Ref. [28] | abstract | confirmed |
| C-005 | Palstra et al., Appl. Phys. Lett. 54, 763 (1989), the other record behind Ref. [28] | abstract | confirmed |
| C-006 | Bhoi et al. 2008, Ref. [31] | full text | confirmed |
| C-007 | Zhao et al. 2008, Ref. [8] | full text | corrected |
| C-008 | Azam et al. 2025, Ref. [16] | full text | corrected |
| C-009 | Marconi et al., Ref. [22] | metadata only | unverified |
| C-010 | Bhoi et al. 2011, Ref. [29] | full text | confirmed |
| C-011 | Kaciulis et al. 2010, Ref. [30] | abstract | confirmed |
| C-012 | Fujioka et al. 2014, Ref. [37] | abstract | removed |
| C-013 | Newbury and Ritchie, Scanning 35, 141, doi:10.1002/sca.21041 | abstract | confirmed |
| C-014 | McCusker et al. 1999, doi:10.1107/S0021889898009856 | abstract | confirmed |
| C-015 | Bean 1964, Rev. Mod. Phys. 36, 31 | metadata only | unverified |
| C-016 | Iida et al. 2020, Ref. [9] | abstract | confirmed |
| C-017 | P. Singh et al., Physica C 650, 1354944 (2026), Ref. [19] | abstract | confirmed |
| C-018 | Meena et al., Ref. [41] | metadata only | unverified |
| C-019 | Dong et al., Natl. Sci. Rev. 11, nwae122 (2024), Ref. [21] | abstract | confirmed |
| C-020 | Wilkinson et al., Sci. Data 3, 160018 (2016) | abstract | confirmed |
| C-021 | Munafo et al., Nat. Hum. Behav. 1, 0021 (2017) | abstract | confirmed |

Statements that rest on unverified sources: the precedent role of Ref. [22] (not used for any verdict), the Bean-model basis for Jc (Ref. [27]; the review's Jc findings rest on Fig. 8b and the paper's own statements) and the comparison of Jc with Ref. [41] (F-06; stated as unchecked). No Contradicted verdict or Critical severity exists.

## Appendix C: Limits of this review

- The Supplementary Information (Sections A and B, Tables ZT1-ZT3, Figs Z1-Z14) was not supplied. B-02 and B-03 could not be evaluated for that reason, and several others (D-01 onset criterion, B-06, G-03 reproducibility check) rest on it in part.
- Values read from figures (lattice parameters, Tc, Hc2 slopes, Jc, densities) carry a reading uncertainty of order 20 % for slopes and +-0.0002 A for a; they are not the authors' numerical data, which are available only on request.
- References [22], [27] and [41] could only be checked at the level of the record. Ref. [28] was checked at abstract level for both records behind its printed citation, which matches neither exactly. References [21], [30] and [38] were read at abstract level only; [29] was read for its EDX passage only.
- The publisher page of the journal version could not be opened, so notices on the journal version were not checked, and the arXiv version (v1) was reviewed; the journal text may differ.
- Phase 7 was done by a separate agent: it re-opened the sources, recomputed the derived numbers and re-read the figures (see 07_verification.md). Citation verification is partial because three sources could only be checked at the level of the record.
- The review is AI-assisted and may contain errors of reading, especially in values read from figures.
