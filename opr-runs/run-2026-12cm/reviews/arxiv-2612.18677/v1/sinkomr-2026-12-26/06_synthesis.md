# Review of "Sulfur Adsorption on Ir(111) and Intercalation at the Graphene/Ir(111) Interface"

| | |
|---|---|
| Paper | arXiv:2612.18677v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper doses elemental sulfur from a cracker source onto Ir(111) and graphene-covered Ir(111), and follows the result by LEED and Auger spectroscopy. The bare-surface results stand: a √3 phase, a split-spot intermediate phase read as dense domain walls, and c(4×2), ordered cleanly by pressure times time. The graphene results stand qualitatively: the same patterns appear beneath graphene only after far larger doses. The main limit is the headline factor of about 1e4: it fits the two dense phases within wide brackets, but is not shown for first √3 order: the graphene doses jump a hundredfold across that onset, leaving the ratio between about 30 and 6e3. The absolute coverage and fluence scales also rest on assumptions that their quoted uncertainties do not include.

**In plain language.** The authors show how much sulfur is needed to build three ordered sulfur patterns on a metal, and that a one-atom-thick carbon layer on top makes this much harder. The patterns and the recipe for the bare metal are convincing. The "ten thousand times harder" figure is a rough number, shown for the two denser patterns but not for the first one.

## 2. What the paper establishes

- A (√3×√3)R30° phase at low dose and c(4×2) at high dose on bare Ir(111) (B-01, B-02), with no further change at higher dose at room temperature (B-03).
- An intermediate phase with six split spots whose separation grows with dose (B-04), consistent with dense domain walls (B-05). No earlier report is visible in the abstract of the closest study (A-02, low confidence).
- The phase boundaries follow pS·t over the bare-surface range, so one source gives all three phases by pressure and time (B-06, B-07, C-07, E-01). This collapse is a strength of the data.
- The coverage formula for the wall phase agrees with the drawn model and with both end structures (C-02), and using LEED spacing as an internal standard for Auger is a sound approach that returns 0.33 and 0.50 ML where the models require them.
- A sulfur Auger feature near 152 eV grows with dose (C-01).
- On graphene-covered Ir, the c(4×2) dose produces no S spots (D-01); partial then extensive moiré loss follows at higher dose (D-03); all three patterns appear beneath graphene (D-04); graphene acts as a barrier (D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The factor of 1e4 is not shown for all three structures (D-05)

The abstract and conclusion say about 1e4 times more sulfur is needed under graphene. From Table 2 and Fig. 2a, the onset ratio is bracketed at about 5e3 to 2e4 for the domain-wall phase and 6e3 to 4e4 for c(4×2), so 1e4 is reasonable there. For first √3 order the bracket is about 30 to 6e3, because the graphene doses go from 3.3 MLE (nothing seen) to 330 MLE (√3) with nothing between (the "factor of 100" on page 7 is this step, not the graphene-to-bare ratio). The best reply is that the figure is an order of magnitude and that each sample-wide pattern under graphene (Fig. 3c-e) was obtained at about 6e3 to 4e4 times a bare-Ir dose giving the same pattern; that describes the doses used, not the dose required. No dose was repeated, the pressures are up to 150 times above the range where pS·t reciprocity was tested, and the film's defect density is not reported. The barrier itself is not in doubt (D-06). Resolution: state the factor per phase with its bracket, or add doses around each onset.

## 4. Minor and cosmetic points

- AES calibration points cover only 0.42 to 0.49 ML and the line is forced through zero; a free-intercept fit to values read from Fig. 2c gives 0.10 ± 0.10 ML intercept. Several preparations of Fig. 2a are not in Fig. 2d (C-03).
- The quoted errors on Θsat and α omit the calibration (C-04).
- DFT binding energies do not establish unit sticking (C-05), so the MLE axis is an uptake-based scale (C-06).
- "S does not adsorb on graphene" rests on LEED, which cannot see disordered sulfur; no Auger data are given for graphene samples (D-02).
- STM is said to verify the graphene, but no STM data are shown (A-03).
- No graphene dose was repeated; control under graphene is not yet tested (E-02).
- Two statements about the earlier study could not be checked beyond its abstract (A-01, D-07).
- Table 2 refers to Figure 2(a)-(e); the panels are in Figure 3 (methods topic 4).

## 6. References

[21], the closest prior study, was read as an abstract only; it is compatible with the paper's account but does not show the exposure comparison. [60] (full text) addresses binding and diffusion, not sticking. [9], which the paper follows for the spacing relation, could not be opened; the relation was checked from geometry instead. [61] was read as an abstract, which does not settle the statement about moiré weakening.

## 7. Methods

LEED identification is sound and the dose reciprocity test is good. The Auger calibration is clever but anchored over a narrow range. Absolute flux is not measured independently. The intercalation study uses LEED alone, five unrepeated doses, without documented graphene quality. No data availability statement or uncertainty budget is given.

## 8. What would settle the open questions

1. Doses that bracket each onset under graphene and on bare Ir within a factor of two, with repeats (resolves I-1).
2. AES on the graphene samples, including the lowest dose.
3. Auger ratios of clean Ir and a completed √3 layer, and a table of all preparations.
4. STM of the graphene film and of the wall phase.
5. An independent flux measurement.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: √3 at low dose | established |
| B-02: c(4×2) at high dose | established |
| B-04: split spots grow with dose | established |
| B-05: splitting from dense domain walls | established |
| B-07: one source, three regimes | established |
| C-07: calibration enables controlled preparation | established |
| D-04: same sequence under graphene | established |
| D-05: about 1e4 times more sulfur | established in part |
| D-06: graphene is an effective barrier | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | c(4×2) only with FeS2 before | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | walls not reported before | 2 | Supported | none | Low |
| A-03 | graphene verified by STM | 1 | Cannot Evaluate | Minor | High |
| B-01 | √3 structure | 1 | Supported | none | High |
| B-02 | c(4×2) structure | 1 | Supported | none | High |
| B-03 | saturation | 1 | Supported | none | High |
| B-04 | six-spot splitting | 2 | Supported | none | High |
| B-05 | dense domain walls | 2 | Supported | none | Medium |
| B-06 | pS·t controls boundaries | 1 | Supported | none | High |
| B-07 | one source, three regimes | 1 | Supported | none | High |
| C-01 | S Auger peak | 1 | Supported | none | High |
| C-02 | coverage from spacing | 1 | Supported | none | High |
| C-03 | AES calibration for all preparations | 2 | Partially Supported | Minor | High |
| C-04 | fit constants | 2 | Partially Supported | Minor | High |
| C-05 | unit sticking from DFT | 2 | Unsupported | Minor | Medium |
| C-06 | MLE transferable scale | 2 | Partially Supported | Minor | High |
| C-07 | calibration enables preparation | 2 | Supported | none | Medium |
| D-01 | no S spots at c(4×2) dose | 1 | Supported | none | High |
| D-02 | no adsorption on graphene | 2 | Unsupported | Minor | High |
| D-03 | partial intercalation | 1 | Supported | none | Medium |
| D-04 | same sequence under graphene | 1 | Supported | none | Medium |
| D-05 | 1e4 times more sulfur | 2 | Partially Supported | Major | Medium |
| D-06 | graphene barrier | 1 | Supported | none | Medium |
| D-07 | earlier exposure comparison | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | practical basis on Ir | 1 | Supported | none | Medium |
| E-02 | control beneath graphene | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pielić et al. 2020 | abstract | confirmed |
| C-002 | Chan and Weinberg 1979 | abstract | confirmed |
| C-003 | Zeppenfeld et al. 1988 | abstract | confirmed |
| C-004 | Bernard Rodríguez and Santana 2018 | full_text | confirmed |
| C-005 | Petrović et al. 2013 | abstract | confirmed |
| C-006 | Grånäs et al. 2012 | abstract | confirmed |
| C-007 | Pielić et al. 2024 | abstract | unverified |
| C-008 | Dennert et al. 1992 | metadata | unverified |
| C-009 | Müller et al. 1996 | metadata | unverified |
| C-010 | Yoon et al. 1998 | metadata | unverified |

## Appendix C: Limits of this review

- The full text of [21] was not reached (publisher 403; two repository hosts not reachable).
- [8], [9], [14] were not opened; [43], [47] and [61] were read as abstracts only.
- Background references without identifiers were not record-checked.
- Numbers read from figures carry reading errors of a few per cent; the Ir 171 eV amplitude is uncertain to about 20 %. The fits to Fig. 2c are the reviewer's, unweighted.
- No raw data are available. No wider priority search was made for A-02.
